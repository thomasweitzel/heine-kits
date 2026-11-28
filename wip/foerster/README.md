# Foerster

Foerster (German for "forester") is an independent Heine site for a compact,
interconnected notebook. It takes inspiration from [Jon Sterling's
forest](https://www.jonmsterling.com/index/): readers can follow links between
notes, open each note on its own, or expand summaries on the home page.

It suits a personal knowledge base, research notebook, or collection of short
technical and mathematical notes that readers may explore in different orders.
The example notes demonstrate the structure; they are starting points for a
site's own content.

Foerster is a work in progress, not yet a kit. It uses Heine's current features
and does not attempt to reproduce every feature of Forester. Once the site and
its presentation are ready, the reusable parts can be extracted into a kit.

## Build and preview

From the `heine-kits` repository root, build and preview it with Heine 0.14.0:

```sh
heine serve --root wip/foerster
```

Use `heine --root wip/foerster` to make a full build without starting the
development server.

## Write notes

Each note has a `.page` file and a Markdown file under `content/en/notes/`.
The directory's `_directory.toml` selects the note template, includes notes in
the `notes` collection, and enables a table of contents. Follow an existing
note's pair of files when adding one. Link to another note with a checked
`page:` link, for example `[Small observations](page:notes/observations)`.

The home page lists the collection by title. Its pagination is configured in
`content/en/index.page`:

```toml
[pagination]
collection = "notes"
per_page = 10
```

Change `per_page` to show more or fewer notes on each listing page. A note with
a `summary` has an expandable summary; a note without one links directly to
its page. Each note's full Markdown is rendered on its own page. This keeps
footnote identifiers and other page-specific Markdown relationships in the
document that owns them.

## Presentation and search

The site follows the browser's light or dark color preference. It uses built-in
KaTeX rendering. Its styles and fonts are local, and no external renderer is
required. Search runs in the browser using Heine's
generated index. Use the search button or press Ctrl+K or Command+K. The
search client is adapted from the Heine starter site. Search requires
JavaScript; the notes and their navigation remain available without it.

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
