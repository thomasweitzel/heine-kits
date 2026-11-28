# Contributing to Heine kits

This repository collects finished Heine kits and their reference sites. A kit
provides templates and presentation resources that another site can install
and adapt. Its reference site shows the structure and configuration the kit
expects.

Kits maintained in this repository live in ordinary directories under `kits/`.
Community kits remain in their authors' repositories. To propose one, add that
repository under `kits/` as a Git submodule and open a pull request here. The
catalog records a particular commit; the author continues to maintain the kit
in its own repository. A kit can be hosted on GitHub, Codeberg, or another
public Git service.

The collection is in its early stages. The conventions below are a starting
point for review and may be refined as kits are submitted.

## Prepare a community kit

Before submitting a community kit, provide:

- A public Git repository with the kit at its root. Its directory name in this
  collection must match `name` in `kit.toml`.
- A valid `kit.toml` declaring the kit version, compatible Heine version range,
  message prefix, and public templates, assets, and components. Follow the
  [Heine kit guide](https://heine.rs/docs/kits/) for the complete contract.
- A working `site/` reference site that selects the kit and demonstrates its
  intended structure. Include the content, configuration, data, templates,
  messages, and other inputs needed to build it. Use example content that
  others may redistribute.
- A `README.md` explaining what the kit is for, how to install and customize
  it, how to build its reference site, which Heine versions it supports, and
  any external tools or services it needs. Include the repository URL and a
  link to a working demo of the submitted kit.
- A license that permits others to use, modify, and redistribute the kit.
  Identify third-party assets and include their applicable license notices.
- One screenshot named `screenshot.webp` at the repository root. It must be
  **1500 × 1000 pixels** and show the kit's rendered site without browser
  chrome or a device mockup. One image may combine light and dark views.

The screenshot and demo should represent the submitted revision. The demo is
hosted by the kit author; the collection does not host it automatically.
Describe any integrations or external renderers in the README, including what
is needed to enable them.

## Check the reference site

Build the reference site with a Heine version in the kit's declared compatible
range. The reference site is copied into a site root; it is not built in place
inside `site/`. For a kit installed at `kits/example` in this repository, the
following creates a separate temporary site and builds it:

```sh
kit_review_tmp=$(mktemp -d)
mkdir -p "$kit_review_tmp/kits"
cp -a kits/example "$kit_review_tmp/kits/example"
cp -a "$kit_review_tmp/kits/example/site/." "$kit_review_tmp/"
heine --root "$kit_review_tmp"
```

Use the actual kit name in place of `example`. If the reference site uses an
external renderer, follow the kit's instructions to install it and supply
Heine's `--allow-external-renderers` flag when building. Check the rendered
pages and the demo at narrow and wide viewport sizes, and check each supported
color scheme. Confirm that links, navigation, and documented features work.

## Submit and update a community kit

1. Publish the kit and its reference site in your Git repository, then publish
   the demo.
2. Fork this repository and add the published kit as a submodule. For example:

   ```sh
   git submodule add https://example.org/author/example.git kits/example
   ```

3. Commit the `.gitmodules` change and submodule reference, and open a pull
   request. Include the kit name, a short description and intended use, the
   repository and demo URLs, the compatible Heine version range, and the
   result of the reference-site build.

The submodule points to a specific commit, so a published kit update does not
change the collection immediately. Collection maintainers handle refreshes;
kit authors do not need to open another pull request for each update. The
collection is intended to refresh references automatically. Until that
automation exists, maintainers can refresh them manually.

By default a refresh follows the repository's default branch. If a different
branch should be used for published kit updates, specify it in the initial
pull request. Keep the demo, screenshot, reference site, documentation, and
compatibility declaration in step with that branch.

Maintainers can fetch the latest tracked revisions with:

```sh
git submodule update --init --remote --checkout
```

This updates the local submodule checkouts. Commit the new submodule references
to publish them in the collection. A collection commit still records exact
revisions; the command alone does not publish an update. Kit owners are
responsible for reviewing and checking their own published updates.

To check out the submodules after cloning this collection, run:

```sh
git submodule update --init --recursive
```

## Removal from the collection

Kit owners are responsible for keeping their kits consistent with the
requirements above. For example, a reference site should build with a declared
compatible Heine version, and its repository, demo, screenshot, and licensing
information should remain available and accurate.

If a kit no longer meets these requirements, a collection maintainer will
normally open an issue identifying the problem and give the owner at least
30 days to respond or correct it. If the issue remains unresolved, the kit may
be removed from the collection. A temporary fetch failure alone does not cause
removal. A kit may be submitted again after the problem is resolved.

Maintainers may remove a kit sooner when continued distribution would be
inappropriate, for example if the repository contains material it has no
right to distribute. Removal affects the collection's reference; it does not
delete the owner's repository.

## Other contributions

Corrections to the collection's documentation and its own kits are welcome as
pull requests. Work under `wip/` is in development and is not a listed kit.
