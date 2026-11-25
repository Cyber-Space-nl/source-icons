# Source Icons

A small, colorable icon font for AI companies, publishers, research organizations, and technology sources. The initial font contains **113 glyphs** in one WOFF2 file (31 KB). Built for [insAIder](https://insaider.nl/).

> **Rights and attribution:** This font combines third-party brand marks. The project code can be reused under the MIT license, but **the icon artwork and the generated font are not offered under a blanket open-source license**. Some source images come from Simple Icons; others were adapted from source websites and do not have a confirmed redistribution license. Brand names and trademarks remain the property of their owners. See [PROVENANCE.json](PROVENANCE.json) and [RIGHTS.md](RIGHTS.md). Check the rights for each icon before using or redistributing it.

## Use

Copy [`dist/source-icons.css`](dist/source-icons.css) and [`dist/source-icons.woff2`](dist/source-icons.woff2) into the same directory and include the stylesheet:

```html
<link rel="stylesheet" href="source-icons.css">
<span class="source-icon si-openai" aria-hidden="true"></span>
```

Icons inherit `color` and `font-size`. Add an accessible name on the surrounding link or control. The available class names and codepoints are in [`dist/icons.json`](dist/icons.json); the website provides a searchable catalog and copyable snippets.

## Build

Use Python 3.10+ and install `pip install -r requirements.txt`, then run `python build.py`. The script converts the locally included SVG and PNG sources into a WOFF2 font. It checks the output glyph mapping against `dist/icons.json` so existing codepoints do not change accidentally. PNG glyphs are traced from the alpha channel, so fine details can vary from the originals. Test icons at their intended display size.

When adding a source, investigate its reuse and trademark terms first. Preserve existing codepoints, update the catalog and CSS deliberately, and document provenance.

## Project status

This project originates from insAIder's source labels. Names and availability may change. The font is independent of the live site and does not load remote images. The catalog website uses Google Fonts for its interface; the icon font itself is local.
