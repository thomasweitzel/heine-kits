# Heine kits

Find a starting point for a site built with [Heine](https://heine.rs/). A kit
provides templates and presentation resources. Its reference site shows how
to use them and gives you content and configuration to adapt.

## Kits

### [Foerster](kits/foerster/)

An interconnected notebook with expandable note summaries, search, and an
Atom feed.

<img src="kits/foerster/screenshot.webp" alt="Foerster notebook in dark and light modes" width="600">

[Foerster guide and requirements](kits/foerster/README.md) · [Kit manifest](kits/foerster/kit.toml)

### [Zolarwind](kits/zolarwind/)

A blog with post listings, tags, Series, search, and an Atom feed.

<img src="kits/zolarwind/screenshot.webp" alt="Zolarwind blog in dark and light modes" width="600">

[Zolarwind guide and requirements](kits/zolarwind/README.md) · [Kit manifest](kits/zolarwind/kit.toml)

The guide links to a live site with its own content and customizations; the
screenshot shows Zolarwind's reference site.

## Try a kit

Install a compatible version of Heine first. Each kit's guide and manifest
state its Heine version requirement. Then clone the collection, including any
community kits, and create a new site. For example, to try Foerster:

```sh
git clone --recurse-submodules https://github.com/thomasweitzel/heine-kits.git
mkdir my-site
mkdir my-site/kits
cp -a heine-kits/kits/foerster my-site/kits/
cp -a my-site/kits/foerster/site/. my-site/
heine --root my-site
heine serve --root my-site
```

For Zolarwind or another kit, replace `foerster` in both paths with that kit's
directory name. Use a new, empty site directory: copying the reference site
into an existing site can overwrite its files.

Heine uses the locally installed kit; it does not download one. The copied
reference site selects the kit in `heine.toml`. Before publishing, follow the
kit's guide to replace its example origin and adapt its content and settings.
See the [Heine kit guide](https://heine.rs/docs/kits/) for the installation
and customization model.

## Contribute

Kits maintained in this repository live directly under `kits/`. Community
kits remain in their authors' repositories and are included as Git submodules.
See [CONTRIBUTING.md](CONTRIBUTING.md) for kit requirements and submissions.
