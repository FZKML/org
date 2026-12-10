# fzkml.org

Source for [fzkml.org](https://fzkml.org), the website of the FZKML open
research organization. It is a static Jekyll site served by GitHub Pages.

## Build

```bash
bundle install
bundle exec jekyll serve          # http://127.0.0.1:4000
JEKYLL_ENV=production bundle exec jekyll build
python3 scripts/check_site.py _site
```

The `Gemfile` uses the `github-pages` gem so that a local build matches a
GitHub Pages branch build. There is no JavaScript, no tracker and no
third-party request; fonts are served from `assets/fonts/` under the SIL Open
Font License.

## Layout

| Path | Contents |
|---|---|
| `_data/sources.yml` | The two source revisions every claim cites, and the fixture pin |
| `_data/` | Navigation, roles, decision rules, stages, status labels, the pilot-a1 manifest |
| `_programs/` | Markdown collection: one page per research program (`/research/:name/`) |
| `_records/` | Markdown collection: one page per evidence record (`/evidence/:name/`) |
| `_layouts/`, `_includes/` | Liquid layouts, header, footer, evidence-entry card, source links |
| `assets/` | CSS, fonts, the proposed federation-key mark |

## Changing a claim

Every factual statement links to a file at a fixed commit. To move to a newer
commit, change the revision in `_data/sources.yml` only after re-reading each
cited file and re-running the evidence records, then update the dates.

Do not add people, members, endorsements, affiliations or a legal status that
the public governance files do not record.
