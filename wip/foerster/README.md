# Foerster

Foerster (German for "forester") is an independent Heine site for a compact,
interconnected notebook. It takes inspiration from [Jon Sterling's
forest](https://www.jonmsterling.com/index/): readers can follow links between
notes, open each note on its own, or expand summaries on the home page.

It suits a personal knowledge base, research notebook, or collection of short
technical and mathematical notes that readers may explore in different orders.
The example notes demonstrate the structure; they are starting points for a
site's own content.

This directory contains the independent site used to develop Foerster. The
reusable [Foerster kit](../../kits/foerster/) is maintained separately within
this repository. Neither attempts to reproduce every feature of Forester.

## Build and preview

From the `heine-kits` repository root, build and preview it with Heine 0.14.0:

```sh
heine serve --root wip/foerster
```

Use `heine --root wip/foerster` to make a full build without starting the
development server.

## Write notes

Each note has its own directory under `content/en/notes/`, named with five
uppercase letters or digits. The directory contains `index.page` and
`index.md`. To reserve a random ID and create its empty directory, run from
the repository root:

```sh
python3 wip/foerster/scripts/reserve-note-id.py
```

The script retries if a name already exists. Keep the resulting directory name
when editing or retitling the note: it forms the note's displayed ID and URL.
Random IDs are checked against this site's existing directories; independently
created sites can still choose the same ID. Generated IDs omit `0`, `O`, `1`,
and `I` to avoid look-alike characters. Git does not track an empty
directory, so add the note files before committing it.

The notes directory's `_directory.toml` selects the note template, includes
notes in the `notes` collection, and enables a table of contents. Follow an
existing note's pair of files when adding one. Link to another note with a
checked `page:` link, for example
`[Small observations](page:notes/B7T3Q/index)`.

The home page lists the collection by title. Its pagination is configured in
`content/en/index.page`:

```toml
[pagination]
collection = "notes"
per_page = 10
```

Change `per_page` to show more or fewer notes on each listing page. Each
published note needs a title, summary, publication time, and author for the
Atom feed. The directory descriptor supplies the author by default; replace
it with your own name. Follow the existing `.page` files for the publication
time format. The example publication times are illustrative. Draft notes can
be marked `draft = true` while being written; when previewed with
`heine serve --root wip/foerster --drafts`, they also need those feed fields.
The home page shows each note's summary in an expandable section; the full
Markdown is rendered on its own page. This keeps footnote identifiers and
other page-specific Markdown relationships in the document that owns them.

## Presentation and search

The site follows the browser's light or dark color preference. It uses built-in
KaTeX rendering. Its styles and fonts are local, and no external renderer is
required. Search runs in the browser using Heine's
generated index. Use the search button or press Ctrl+K or Command+K. The
search client is adapted from the Heine starter site. Search requires
JavaScript; the notes and their navigation remain available without it.

The notes collection also produces an Atom feed and a sitemap. The configured
origin, `https://example.org`, is a reserved example: replace `site.origin` in
`heine.toml` with the site's real origin before publishing it. Review the
configured time zone, default author, and empty-feed metadata at the same time.

The search form in `templates/base.tera` sets the number of results per page:

```html
data-results-per-page="10"
```

Change that value to adjust search pagination independently of the note listing.

Links written with `page:` use dotted underlines. Absolute HTTP(S) links use
solid underlines, including absolute links to this site. Use checked `page:`
links for local pages to obtain the local style and build-time checking.

The site distributes KaTeX 0.18.5 and Inria Sans locally. Their copyright
and license notices are in `content/assets/katex/NOTICE.txt` and
`content/assets/fonts/NOTICE.txt`.

Foerster's original site files are available under the [MIT License](LICENSE).
The search client is adapted from Heine's MIT-licensed starter site. Third-party
assets retain the licenses declared in their accompanying notices and sidecars.

This site's configuration requires a licensing declaration for every copied
asset, including assets you create. Add an adjacent `.license` sidecar, or add
the asset's output path to a licensing group in `heine.toml`. The existing
`foerster` group covers the listed original assets; use it for additional
assets only if its copyright and license information applies. See Heine's
[published-artifact licensing guide](https://heine.rs/docs/asset-licensing/index.html)
for declarations and license texts.
