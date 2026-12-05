# Zolarwind

Zolarwind is a Heine kit descended from the former Zola theme. It is not a
Zola theme and is not compatible with Zola. It requires Heine 0.14.2 or later
in the 0.14 series.

<img src="screenshot.webp" alt="Zolarwind reference site shown in dark and light modes" width="750">

[weitzel.dev](https://weitzel.dev/) is a live site using Zolarwind with its
own content and customizations.

The kit provides a compact blog design that follows the reader's light or dark
preference. It includes a responsive navigation menu, chronological card listings, tag and series indexes,
client-side search, syntax highlighting, a code-copy control, local Fira Code
and STIX Two Math fonts, built-in MathML and KaTeX styling, opt-in tables of
contents, keyboard-scrollable wide tables, and an in-flow Hip Hippo
interjection component. It does not configure or run external renderers,
comment systems, analytics, or deployment services.

## Hip Hippo interjections

Use `zolarwind.hippo` for an authored in-flow interjection that is neither a
quotation nor a supplementary aside. Its body remains ordinary Markdown:

```markdown
:::component[zolarwind.hippo]
This text remains part of the article.
:::
```

The component has no arguments and requires a non-empty body. Its presentation
is part of Zolarwind, while the surrounding page and the prose remain site
owned.

## Use the reference site

Install this directory at `kits/zolarwind/` in a Heine project. Then copy the
contents of `kits/zolarwind/site/` into an otherwise empty project root and
build it:

```sh
cp -a kits/zolarwind/site/. .
heine --root .
```

The reference site is a complete ordinary Heine site. It selects Zolarwind,
uses six renderer-free posts, includes built-in math, and exercises
pagination, tags, series, feeds, search, the 404 page, and an opt-in table of
contents. It has no deployment configuration. Replace its example content,
site data, legal pages, and origin before you publish it.

## Mathematics

The reference site uses `math = "katex"` in `heine.toml`. Change it to
`math = "mathml"` to use native browser rendering. Both modes work with the kit's
templates: native MathML uses STIX Two Math, while KaTeX uses its bundled
stylesheet and WOFF2 fonts. The supplied templates link the KaTeX stylesheet
when their `main` Markdown input contains KaTeX math. If you add math through
another input, template block, or renderer, link any resources it needs.

The kit's KaTeX 0.19.1 stylesheet and matching fonts live under
`assets/katex-builtin/`; the stylesheet retains only WOFF2 font sources.
They have their own license declarations. The [Heine math guide](https://heine.rs/docs/math/)
describes supported input and renderer limits.

## Customize a site

The copied root templates are deliberate adapters for Zolarwind's public
templates. Extend a public template when the site needs a local presentation
change. Keep site-specific integrations in root-owned templates and assets.

Fenced code blocks use a left-to-right base direction. To change the default,
load a site stylesheet after the kit stylesheet and override
`.prose pre:not([dir])`, including `direction` and `text-align`. For an
individual right-to-left block, use trusted HTML such as
`<pre dir="rtl"><code>...</code></pre>`; HTML code content must be escaped and
does not receive fenced-code highlighting.

The kit's `assets/js/search.js` was copied from the Heine starter kit. When
updating it, review changes to Heine's
`starter-site/kits/starter/assets/js/search.js` and check them against
Zolarwind's search template and styles. Zolarwind owns its copy and can adapt
it independently.

Zolarwind commits `assets/css/site.css`, so building an ordinary site needs
only Heine. Node.js and Tailwind are contributor tools for changes to
`styles/tailwind.css`. The stylesheet also scans the installed site's
`content/` and `templates/` directories, so rebuild it after adding a Tailwind
utility class to either location. Run these commands from the project root,
where `kits/zolarwind/` is installed:

```sh
npm --prefix kits/zolarwind ci
npm --prefix kits/zolarwind run css:build
```

Commit the regenerated stylesheet with its source change. The generated file
retains Tailwind CSS's license notice. The kit includes REUSE sidecars for the
KaTeX stylesheet and fonts, Fira Code, STIX Two Math, and its default Unsplash
banner. Heine makes their declared licensing facts available to templates,
including through `attributions()`, and publishes the corresponding license
texts under `LICENSES/`. It does not publish the sidecars.

Zolarwind's authored files, including Thomas Weitzel's articles in the
reference site, are available under the [MIT License](LICENSE). This applies
to the copies distributed with the kit; other publications of those articles
may have different terms. Copied assets retain their own declared licenses.
