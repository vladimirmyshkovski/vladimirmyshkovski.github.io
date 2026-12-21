# vladimirmyshkovski.github.io

Personal site of Vladimir Myshkovski — plain HTML and CSS, no build step.

Live at <https://vladimirmyshkovski.github.io>.

## Files

- `index.html` — the page
- `style.css` — styles (light and dark via `prefers-color-scheme`)
- `llms.txt` — plain-markdown summary for LLMs and AI search
- `images/` — portrait and favicon
- `scripts/update_v_prs.py` — updates the merged V pull request count in `index.html`
- `.github/workflows/update-v-prs.yml` — daily GitHub Action that fetches the count from GitHub and commits it if changed

The only JavaScript on the page is the GoatCounter analytics snippet in `index.html`.
