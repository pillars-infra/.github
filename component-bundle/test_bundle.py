import copy
import json
from pathlib import Path
import unittest

import bundle

ROOT = Path(__file__).resolve().parent / "testdata"
DECLARATION = json.loads((ROOT / "delivery/components.json").read_text())
IMAGES = {"runtime": "example.test/web@sha256:" + "1" * 64}


class Bundle(unittest.TestCase):
    def build(self, images=IMAGES, **change):
        declaration = copy.deepcopy(DECLARATION)
        declaration["components"]["web"].update(change)
        return bundle.build(ROOT, "web", declaration, images)

    def test_every_answer_is_bound_and_nothing_of_helm_is_left(self):
        built = self.build()
        objects = {item["document"]["kind"]: item for item in built["resources"]}
        self.assertEqual(set(objects), {"Deployment", "PersistentVolumeClaim"})
        deployment, claim = objects["Deployment"]["document"], objects["PersistentVolumeClaim"]
        self.assertEqual(deployment["metadata"]["labels"]["app.kubernetes.io/managed-by"], "pillars-infra")
        self.assertEqual(deployment["spec"]["template"]["spec"]["volumes"], [{"name": "scratch", "emptyDir": {}}])
        self.assertEqual((claim["ownership"], claim["retainOnUninstall"]), ("init-once", True))
        self.assertEqual(claim["document"]["metadata"]["annotations"], {})
        self.assertIn("--address=https://${web.domain}/${installation.namespace}",
                      [item.get("template") for item in built["bindings"]])
        self.assertEqual({item["name"] for item in built["excludedHelmResources"]}, {"web-test", "web-extra"})
        self.assertEqual([item["kind"] for item in built["healthChecks"]], ["deployment-ready"])

    def test_unsafe_releases_are_refused(self):
        for reason, change in {
            "must not carry Secret": {"values": {"domain": "placeholder.invalid", "secret": True}},
            "has no digest": {"images": {"runtime": "example.test/web@latest"}},
            "nothing to install": {"only": ["Service"]},
            "unknown fields": {"chartt": "x"},
            "the same object twice": {"add": [{"apiVersion": "v1", "kind": "PersistentVolumeClaim", "metadata": {"name": "web"}}]},
        }.items():
            with self.subTest(reason), self.assertRaisesRegex(ValueError, reason):
                self.build(**change)
        leftover = copy.deepcopy(DECLARATION)
        leftover["placeholders"] = ["--domain="]
        with self.assertRaisesRegex(ValueError, "would keep the placeholder"):
            bundle.build(ROOT, "web", leftover, IMAGES)


if __name__ == "__main__":
    unittest.main()
