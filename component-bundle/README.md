# Shared release steps

Two build steps that the product repositories use by commit, so that none of them keeps a copy. Each product
still builds, tests, signs and publishes everything in its own repository.

## Component files

`pillars-infra/.github/component-bundle` renders a product's own charts into `<component>.bundle.json`. The product
publishes these files in its release and lists them in `delivery-manifest.json`. An installer downloads them from
there, checks the digest and fills in the owner's answers. It needs no Helm and knows nothing about the product.

The declaration lives in the product repository, one folder below its root (`delivery/components.json`):

| Field | Meaning |
| --- | --- |
| `namespace` | Namespace that stands in for the one the owner chooses |
| `answers` | Placeholder text and the setting that replaces it |
| `placeholders` | Further text that must not remain in any object |
| `components.<name>.chart`, `release`, `values` | Chart folder, Helm release name (default: the component) and values |
| `components.<name>.image` | Name of the image given to the step; it fills `image.repository` and `image.digest` |
| `only`, `without`, `exclude` | Objects to take, to leave to another component, or to drop |
| `initOnce` | Objects that are created once and kept on uninstall |
| `clusterKinds` | Custom kinds without a namespace |
| `add`, `append`, `bind` | Extra objects, extra list entries, and values that are replaced as a whole |

Objects are named `Kind` or `Kind/name`, where `*` stands for anything. The step fails on a Secret, an image without
a digest, an install hook or a placeholder that nothing replaces.

## Cutting a release

`.github/workflows/cut-release.yml` is a reusable workflow. It accepts a new version from `main` once every check of
that commit has passed, creates the tag and starts the product's release workflow on it. Nobody pushes a tag.

## Changing what products share

A component name, a setting name or the file format is an interface between a product and its installers. Change it in
this order: the product accepts both forms and releases, the installer moves to the new form, and a later product
release drops the old one.
