# Publishing Docs with Zensical

D4 generates Markdown pages and an architecture index. Zensical turns them,
together with the project's hand-written docs, into a searchable static site.
The data-platform pilot uses this workflow with a pinned Zensical image.

**Boundary:** Zensical owns the site and navigation; D4 owns the model and the
generated pages. D4 does not generate the whole site or take over your theme.

## 1. Align the docs root

Set the same directory in both configs:

```yaml
# d4.config.yaml
docs_dir: docs        # or .d4-docs
```

```toml
# zensical.toml
[project]
docs_dir = "docs"     # must match d4.config.yaml
```

D4 render targets can use the `{docs}` token so the folder is controlled by the
config, not repeated in every output path.

## 2. Add a Zensical config

Start from [`templates/publishing/zensical.toml`](../templates/publishing/zensical.toml)
and replace the placeholders:

- `{{SITE_NAME}}` and `{{SITE_URL}}`;
- `{{DOCS_DIR}}` — the same value as `d4.config.yaml`;
- the `nav` entries for your generated and hand-written pages.

Keep these settings:

```toml
[project.validation]
invalid_links = true
invalid_link_anchors = true

[project.markdown_extensions]
pymdownx.superfences.custom_fences = [
  { name = "mermaid", class = "mermaid", format = "pymdownx.superfences.fence_code_format" },
]
```

The Mermaid fence is required for the embedded diagrams in D4 Markdown pages.
Link validation complements D4's own link checker.

## 3. Validate nav coverage

D4 pages must be reachable from `nav`. Run:

```bash
python3 scripts/check-docs-nav.py \
  --arch system.arch.yaml \
  --config d4.config.yaml \
  --zensical zensical.toml
```

The helper checks that:

- Zensical `docs_dir` matches D4 `docs_dir`;
- every generated Markdown page and architecture index appears in `nav`;
- every local nav entry resolves to a file.

It does not rewrite your nav. Add the missing entries manually.

## 4. Build locally

Use the pinned image:

```bash
docker run --rm \
  --user "$(id -u):$(id -g)" \
  -v "$PWD":/docs -w /docs \
  zensical/zensical:0.1.6 build --clean
```

Or copy [`templates/publishing/build-docs.sh`](../templates/publishing/build-docs.sh)
to `scripts/build-docs.sh` and run it:

```bash
./scripts/build-docs.sh
```

The output is `site/`. Do not commit it; build it in CI or a deploy job.

### 4.1 Publish SVG diagrams

Draw.io SVGs can carry HTML labels in `<foreignObject>`, which browsers render
but Inkscape, librsvg, Office, and cairosvg do not. For a published diagram,
export with the plain-text fallback:

```bash
drawio --no-sandbox --export --format svg --theme light \
  --border 10 --size diagram --embed-svg-fonts false \
  --output docs/architecture/L2.svg docs/architecture/L2.drawio
```

Do not use `--optimize-svg` for published SVGs. Optimized files keep the HTML
labels and remove the fallback, so the diagram looks blank in non-browser
viewers. Verify with cairosvg, librsvg, or Inkscape before publishing.

## 5. Add the CI job

Merge the snippet in
[`templates/publishing/docs-ci.yml`](../templates/publishing/docs-ci.yml) into
the project workflow. It runs the nav check and then builds the site with the
pinned image. Any broken link or missing nav page fails the job.

## 6. Publish

Upload `site/` to GitHub Pages, an object store, nginx, or any static host. Keep
the Zensical image pinned per release. Re-run the nav check whenever a render
target is added, renamed, or moved.

## 7. Style the generated page

The D4 markdown adapter emits class hooks on its Nodes/Relationships tables
(`div.d4-table-wrap`, `table.d4-table`, `td.d4-id`, `td.d4-status`,
`td.d4-std`, `span.d4-muted`) and on the class-legend chips (`span.d4-chip`).
Copy the small recipe stylesheet
[`templates/publishing/d4-docs.css`](../templates/publishing/d4-docs.css)
into your site's extra CSS to get compact rows, unbreakable ID chips and
endpoint IDs, styled legend chips, and tables that scroll inside the content
column when long traceability IDs cannot wrap. Without it the pages render
fine but unstyled.

## Troubleshooting

| Symptom | Fix |
| :--- | :--- |
| `docs_dir mismatch` | Make Zensical `docs_dir` and D4 `docs_dir` identical |
| `D4 page missing from nav` | Add the generated page to `[project].nav` |
| `nav entry does not resolve` | Fix the path or generate the missing page |
| Mermaid renders as code | Add the custom fence configuration |
| Broken links in CI | Run `zensical build` locally and fix the reported target |
