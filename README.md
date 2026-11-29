# Southern Miss budget project

The project has two parts:

- **[github/](github/README.md)** — the self-contained public report, source guide, supporting CSVs and cited PDFs. Upload the contents of this folder to the public repository. Open `github/index.html` locally to read the report.
- **private_analysis/** — your complete analysis script, original CSV inputs, broader analysis results, foundation material and working notes. This folder is ignored by Git.

The HTML report and source guide use the same financial values as before the split. The public CSV inputs are limited to rows cited by the report's source guide; the full original inputs remain private. Original source PDFs are kept intact, so the public PDFs also contain information beyond the report.

## Publishing

Nothing has been committed or pushed by this cleanup. The simplest publication is to upload **only the contents of `github/`** into a fresh repository. That folder works on GitHub Pages without a build step.

The existing root Git repository already tracked the old analysis files. `.gitignore` prevents the new private folder from being added, but it does not remove old commits or anything previously published. Publishing this existing repository's history may therefore include earlier analysis. No history was rewritten.

Installed editor/agent tools remain local and ignored. Temporary audit screenshots, browser profiles, print previews and obsolete UI-refinement helpers were removed.
