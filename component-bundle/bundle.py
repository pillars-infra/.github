#!/usr/bin/env python3
"""Turn a product's own charts into component files that an installer can apply as they are.

Use: bundle.py DECLARATION OUTPUT_FOLDER [--image NAME=REPOSITORY@sha256:DIGEST ...]
Needs helm and PyYAML. The declaration is described in README.md.
"""
import argparse
from fnmatch import fnmatchcase
import json
from pathlib import Path
import re
import subprocess

import yaml

CLUSTER_KINDS = {"Namespace", "ClusterRole", "ClusterRoleBinding", "CustomResourceDefinition", "StorageClass",
                 "PersistentVolume"}
PINNED = re.compile(r"[^\s@]+@sha256:[0-9a-f]{64}")
FIELDS = {"chart", "release", "image", "values", "clusterKinds", "initOnce", "retain", "exclude", "only", "without",
          "add", "append", "bind", "timeoutSeconds"}


def walk(value, path=()):
    """Every text in a document with the path that leads to it."""
    if isinstance(value, dict):
        for key, item in value.items():
            yield from walk(item, path + (str(key),))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from walk(item, path + (str(index),))
    elif isinstance(value, str):
        yield path, value


def pointer(path):
    return "/" + "/".join(part.replace("~", "~0").replace("/", "~1") for part in path)


def locate(document, address):
    """The container and key that a JSON pointer names."""
    *path, last = [part.replace("~1", "/").replace("~0", "~") for part in address.split("/")[1:]]
    for part in path:
        document = document[int(part)] if isinstance(document, list) else document[part]
    return document, int(last) if isinstance(document, list) else last


def answers_in(document, answers):
    """Where the owner's answers go: each placeholder, longest first, so none hides inside another."""
    marks = sorted(answers, key=len, reverse=True)
    for path, text in walk(document):
        if text in answers:
            yield {"input": answers[text], "jsonPointer": pointer(path), "expectedBase": text}
            continue
        template, used = text, []
        for mark in marks:
            if mark in template:
                template = template.replace(mark, "${" + answers[mark] + "}")
                used.append(answers[mark])
        if used:
            yield {"input": used[0], "jsonPointer": pointer(path), "expectedBase": text, "template": template}


def named(document, names):
    """Names are KIND or KIND/NAME, and * stands for anything."""
    full = document["kind"] + "/" + document["metadata"]["name"]
    return any(document["kind"] == name or fnmatchcase(full, name) for name in names)


def helm(root, name, declared, namespace, images):
    values = dict(declared.get("values", {}))
    if "image" in declared:
        repository, digest = images[declared["image"]].split("@")
        values["image"] = {"repository": repository, "digest": digest}
    rendered = subprocess.run(
        ["helm", "template", declared.get("release", name), str(root / declared["chart"]), "-n", namespace,
         "--include-crds", "-f", "-"], input=json.dumps(values).encode(), stdout=subprocess.PIPE, check=True).stdout
    return [document for document in yaml.safe_load_all(rendered) if document]


def build(root, name, declaration, images):
    declared, namespace, answers = declaration["components"][name], declaration["namespace"], declaration["answers"]
    unknown = set(declared) - FIELDS
    if unknown:
        raise ValueError(f"{name}: unknown fields {sorted(unknown)}")
    result = {"schemaVersion": 1, "componentId": name, "resources": [], "bindings": [], "healthChecks": [],
              "excludedHelmResources": []}
    for document in json.loads(json.dumps(declared.get("add", []))) + helm(root, name, declared, namespace, images):
        kind, metadata = document["kind"], document["metadata"]
        annotations, labels = metadata.get("annotations", {}), metadata.get("labels", {})
        hook = annotations.get("helm.sh/hook", "")
        if hook and "test" not in hook:
            raise ValueError(f"{name}: {kind}/{metadata['name']} is a {hook} hook, which only Helm can run")
        if hook or named(document, declared.get("exclude", [])):
            result["excludedHelmResources"].append({"kind": kind, "name": metadata["name"],
                                                    "reason": "Helm test" if hook else "not part of this component"})
            continue
        if "only" in declared and not named(document, declared["only"]) or named(document, declared.get("without", [])):
            continue
        if kind == "Secret":
            raise ValueError(f"{name}: a release must not carry Secret/{metadata['name']}")
        if kind not in CLUSTER_KINDS | set(declared.get("clusterKinds", [])):
            metadata.setdefault("namespace", namespace)
        for key in [key for key in annotations if key.startswith("meta.helm.sh/") or key == "helm.sh/resource-policy"]:
            del annotations[key]
        if labels.get("app.kubernetes.io/managed-by") == "Helm":
            labels["app.kubernetes.io/managed-by"] = "pillars-infra"
        for change in declared.get("append", []):
            if named(document, [change["to"]]):
                parent, key = locate(document, change["jsonPointer"])
                if isinstance(parent, dict):
                    parent.setdefault(key, [])
                parent[key].append(change["value"])

        crd = kind == "CustomResourceDefinition"
        once = named(document, declared.get("initOnce", []))
        identity = f"{document['apiVersion']}/{kind}/{metadata.get('namespace', '')}/{metadata['name']}"
        result["resources"].append({
            "resourceId": identity, "ownership": "shared-crd" if crd else "init-once" if once else "infra-managed",
            "stage": "crd" if crd else "apply", "retainOnUninstall": crd or once, "document": document})
        found = []
        for bind in declared.get("bind", []):
            if named(document, [bind["to"]]):
                parent, key = locate(document, bind["jsonPointer"])
                found.append({"input": bind["input"], "jsonPointer": bind["jsonPointer"], "expectedBase": parent[key]})
        whole = tuple(bind["jsonPointer"] + "/" for bind in found)
        # A value that is replaced as a whole needs no answers inside it.
        found = [bind for bind in answers_in(document, answers) if not bind["jsonPointer"].startswith(whole)] + found
        result["bindings"] += [{"resourceId": identity, **bind} for bind in found]
        if kind in ("Deployment", "DaemonSet"):
            result["healthChecks"].append({"kind": kind.lower() + "-ready", "resourceId": identity,
                                           "timeoutSeconds": declared.get("timeoutSeconds", 240)})
    check(name, result, declaration)
    return result


def check(name, result, declaration):
    """What an installer relies on: known images, and no placeholder that it would leave behind."""
    if not result["resources"]:
        raise ValueError(f"{name}: nothing to install")
    documents = {resource["resourceId"]: json.loads(json.dumps(resource["document"])) for resource in result["resources"]}
    if len(documents) != len(result["resources"]):
        raise ValueError(f"{name}: the same object twice")
    for bind in result["bindings"]:
        parent, key = locate(documents[bind["resourceId"]], bind["jsonPointer"])
        parent[key] = bind.get("template", "answer")
    for identity, document in documents.items():
        for path, text in walk(document):
            if path[-1] == "image" and not PINNED.fullmatch(text):
                raise ValueError(f"{name}: {identity} uses {text}, which has no digest")
            if any(mark in text for mark in [*declaration["answers"], *declaration.get("placeholders", [])]):
                raise ValueError(f"{name}: {identity} would keep the placeholder {text!r} at {pointer(path)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("declaration", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--image", action="append", default=[], metavar="NAME=REFERENCE")
    parser.add_argument("--only", action="append", help="build this component alone; may be repeated")
    args = parser.parse_args()
    declaration = json.loads(args.declaration.read_text())
    images = dict(item.split("=", 1) for item in args.image)
    for name, reference in images.items():
        if not PINNED.fullmatch(reference):
            raise SystemExit(f"image {name} needs a digest: {reference}")
    args.output.mkdir(parents=True, exist_ok=True)
    for name in args.only or declaration["components"]:
        path = args.output / f"{name}.bundle.json"
        # Chart paths start at the repository, whose delivery folder holds the declaration.
        bundle = build(args.declaration.resolve().parents[1], name, declaration, images)
        path.write_text(json.dumps(bundle, indent=2) + "\n")
        print(path.name, len(bundle["resources"]), "objects")


if __name__ == "__main__":
    main()
