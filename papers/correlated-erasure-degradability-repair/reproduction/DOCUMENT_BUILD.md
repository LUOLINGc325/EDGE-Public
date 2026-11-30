# Document exports

The rendering pipeline reads hash-pinned Markdown and leaves the source bytes unchanged.
It creates two views of the same Pandoc mathematical nodes:

- `manuscript/paper.html` and `manuscript/guide.zh.html`: static HTML with inline CSS and native MathML. There are no scripts, external stylesheets, fonts, or other external rendering assets. Ordinary bibliography hyperlinks remain links.
- `manuscript/paper.pdf` and `manuscript/guide.zh.pdf`: A4 documents paginated with WeasyPrint. Mathematical expressions are embedded vector SVG paths, generated locally by MathJax. The 66 existing explicit equation numbers are typeset separately at the right margin; they are neither renumbered nor omitted.

The PDF conversion uses the source mathematical nodes in their original order. Its conversion record retains each original TeX expression, its display/inline mode, and any original equation tag. MathML conversion must account for every mathematical node. A source hash mismatch, malformed SVG, or mathematical parse error stops the build.

The final Markdown contains some mathematical-looking text written as ordinary prose rather than inside mathematical delimiters. The renderer preserves that source formatting. It does not infer new mathematical delimiters or edit mathematical content.

## Versions used

| Component | Version |
| --- | --- |
| Python | 3.12.14 |
| Pandoc | 3.1.11.1 |
| Node.js | 24.22.3 |
| `mathjax-full` | 3.2.2 |
| WeasyPrint | 70.0 |
| PyMuPDF | 1.26.6 |
| Pillow | 13.0.0 |
| Poppler `pdftoppm` | 26.05.0 |

The font families are DejaVu Serif/Sans, Noto Sans Math, Latin Modern Math, and Noto Serif/Sans CJK SC. PDF formula glyphs are SVG paths. Chinese guide text uses the system Noto CJK font collection.

The initial environment exposed XeLaTeX and Chromium launchers without a usable TeX package tree or browser binary. A Tectonic bundle fetch was unavailable. The successful build therefore uses the documented local MathJax/WeasyPrint route; no XeLaTeX or browser compilation is claimed.

## Rebuild

Run from this case directory after installing the listed system tools/fonts and Python requirements. Install `mathjax-full@3.2.2` into an intermediate build directory and pass its actual package directory. For example:

```sh
python -m pip install -r code/requirements-docs.txt
doc_build_dir="$(mktemp -d)"
npm install --prefix "$doc_build_dir" mathjax-full@3.2.2

python code/build_documents.py \
  --source manuscript/paper.en.md \
  --sha256 37f003b7361d3496f0a4afafaa8506bab49f08098fa2ee0f5de88ab67d90ba38 \
  --output manuscript/paper \
  --mathjax-root "$doc_build_dir/node_modules/mathjax-full" \
  --scratch "$doc_build_dir/render" \
  --title 'Exact reconstruction and quantum repair of flagged subsystem channels'

python code/build_documents.py \
  --source manuscript/guide.zh.md \
  --sha256 a631ead57ab88574ec77c9525475180afddb0fae8cd51cc086f79a9cf07db940 \
  --output manuscript/guide.zh \
  --mathjax-root "$doc_build_dir/node_modules/mathjax-full" \
  --scratch "$doc_build_dir/render" \
  --language zh-CN \
  --title '中文导读：旗标子系统通道的精确重建与量子修复'

python code/check_document_render.py \
  --pdf manuscript/paper.pdf --pdf manuscript/guide.zh.pdf \
  --out "$doc_build_dir/qa"
```

The QA helper rasterizes every PDF page with Poppler, creates contact sheets, and records text bounds and file hashes. These machine checks complement visual inspection; they do not establish mathematical validity. `review/document_render/RENDER_QA.json` records the completed review of the delivered files. Raster images and intermediate SVG are temporary build materials.

Rebuilding with different system libraries or fonts can produce a different PDF hash even when the source and visible content agree. The delivered-file hashes are recorded separately from source hashes.
