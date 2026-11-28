# Foerster

Foerster is a Heine kit for an interconnected notebook. Its reference site
shows short notes with expandable summaries, checked links, search, an Atom
feed, and light and dark presentation. It takes inspiration from [Jon
Sterling's forest](https://www.jonmsterling.com/index/).

The kit requires Heine 0.14.x. It is distributed in the `kits/foerster/`
directory of this repository. Its original files use the [MIT License](LICENSE);
the distributed fonts, KaTeX resources, and adapted search client retain their
own notices and licensing declarations.

## Start a site

Install this directory as `kits/foerster/` in a new, empty site directory.
Then copy its reference site into the site root and build it:

```sh
cp -a kits/foerster/site/. .
heine
heine serve
```

The reference site's `heine.toml` selects the kit. Before publishing, replace
`site.origin`, the example author in `content/en/notes/_directory.toml`, and
the empty-feed author and time zone in `heine.toml`. Change `data/site.toml`
and the home page to give the site its own name and introduction. Override the
`foerster-notes-feed-title` Fluent message to change the feed title. The
example publication times are illustrative.

## Notes and navigation

Foerster expects a `notes` collection, a `notes` search index, and a `notes`
Atom feed. Its home page paginates that collection. The reference site orders
notes by title; change the collection order and page size in the site
configuration and home page metadata as needed. Notes need a title, summary,
publication time, and author for the feed. See Heine's [collections](https://heine.rs/docs/collections/)
and [Atom feeds](https://heine.rs/docs/atom-feeds/) guides for their contracts.

A note can supply a displayed identifier in its `.page` file:

```toml
[extra]
note_id = "A7K3Q"
```

Omit it to show only the note title. The displayed identifier does not set the
URL; the content path determines that. The reference notes use five-character
directory names, but Foerster does not require that convention. To reserve an
optional random ID in an existing notes directory, run from the site root:

```sh
python3 kits/foerster/scripts/reserve-note-id.py content/en/notes
```

The script creates an empty directory and retries names already present. Git
does not track the directory until it contains a tracked file. Random IDs from
independent checkouts can collide; site owners can use any other method or
omit identifiers.

## Customize

The public `base.tera`, `home.tera`, and `note.tera` templates can be extended
from site templates using names such as `kit/foerster/note.tera`. Public assets
can be replaced by site assets at the same IDs. The kit's interface messages
use the `foerster-` Fluent prefix and can be overridden or translated in the
site's locale resources. The supplied reference site uses English; add locales
using Heine's [internationalization guide](https://heine.rs/docs/internationalization/).

The search result page size is a kit setting. The default is 10; override it
in the site configuration:

```toml
[kit.extra]
search_results_per_page = 20
```

The contents navigation appears beside the page on wide screens. Light and
dark presentation follows the reader's browser preference. Search requires
JavaScript; notes remain readable without it.

## Math and licensing

The reference site uses `math = "katex"`. Set `math = "mathml"` for native
MathML with STIX Two Math. To disable math parsing, omit the `math` setting or
set it to `"off"`. In that mode, replace or remove the reference site's math
expressions; otherwise, their TeX source appears as text.
The kit distributes KaTeX CSS and WOFF2 fonts and STIX Two Math. As in the
starter kit, pages link the KaTeX stylesheet in each mode. See Heine's
[math guide](https://heine.rs/docs/math/) for limitations and resource details.

The reference site requires licensing declarations for copied assets. When
adding your own assets, use a suitable adjacent `.license` sidecar or a
licensing group in `heine.toml`. Kit assets carry their own declarations. If
you replace an asset, declare the replacement's actual licensing facts; the
kit asset's sidecar does not apply to it. See the [published-artifact licensing guide](https://heine.rs/docs/asset-licensing/).

## Tests

From this repository's root, run:

```sh
python3 -m unittest discover -s kits/foerster/tests -v
```

Set `HEINE_BIN` to use a particular Heine binary. The test builds a temporary
site from the copied reference and checks the kit's math modes and optional
note identifiers.
