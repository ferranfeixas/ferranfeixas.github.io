# Ferran Feixas academic website

Personal academic website for Ferran Feixas, built with [Quarto](https://quarto.org/) and deployed to GitHub Pages.

## Preview locally

1. Install Quarto from <https://quarto.org/docs/get-started/>.
2. From the repository root, run `quarto preview`.
3. Open the local URL printed by Quarto. Changes to `.qmd`, SCSS and data files are re-rendered automatically.

Run a production build with:

```bash
quarto render
```

The rendered site is written to `_site/` and is intentionally not committed.

## Where to edit content

- Homepage: `index.qmd`
- Research: `research.qmd`
- Publications page introduction and book chapters: `publications.qmd`
- Team introduction: `team.qmd`
- Projects introduction: `projects.qmd`
- Teaching: `teaching.qmd`
- Web CV: `cv.qmd`
- Contact and profile links: `contact.qmd`
- Site-wide navigation, metadata and footer: `_quarto.yml`
- Visual design: `assets/css/styles.scss`

## Update the team

Edit `data/team.yml`. Each team member has a name, role, photo path, short research topic, supervision line, status and display order. Keep descriptions short.

To replace a team photo, add a JPEG to `assets/images/team/` using the path recorded in `data/team.yml`. CSS applies a consistent 4:5 crop automatically; manual cropping is not required. If a file is absent, the site uses a neutral placeholder.

Expected photo filenames include:

- `daniel-bosch.jpg`
- `aqza-elza-john.jpg`
- `clara-sabria.jpg`
- `cristina-berga.jpg`
- `hande-abes.jpg`
- `helena-girame.jpg`
- `itzel-muro-puente.jpg`
- `raul-lago-saavedra.jpg`

## Update Ferran's portrait

Replace `assets/images/profile/ferran-feixas.jpg` to update the homepage portrait. CSS applies a consistent crop automatically.

## Add or edit a publication

The complete journal list lives in `data/publications.yml`. Add new items at the top with:

```yaml
- id: 71
  year: 2027
  citation: "Authors. “Title” Journal 2027, volume, pages"
  doi: 10.xxxx/example
```

Use a DOI only after verifying it. Representative publications shown on the homepage are controlled by `data/selected-publications.yml`; matching BibTeX records are kept in `publications.bib`.

## Update a project

Edit `data/projects.yml`. Keep the public description scientific and concise; funding amounts are deliberately omitted from the cards.

## CV policy

The web CV is maintained in `cv.qmd`. The source PDF is deliberately not included or linked from the public website.

## Update external profiles

Validated links appear in `_quarto.yml` and `contact.qmd`. Google Scholar and LinkedIn are intentionally omitted until their exact URLs are supplied.

## Data rendering

`scripts/render_data.py` converts the small YAML data files into HTML fragments under `_generated/` before every Quarto render. It uses only the Python standard library, so there are no Python packages to install for the site build. Generated fragments are committed to make changes easy to review, but they should be regenerated through `quarto render` or `python3 scripts/render_data.py` rather than edited directly.

## Deployment

`.github/workflows/publish.yml` renders and deploys the site whenever `main` is updated. In the GitHub repository settings, set **Pages → Build and deployment → Source** to **GitHub Actions**. The user-site repository `ferranfeixas/ferranfeixas.github.io` will then publish at <https://ferranfeixas.github.io>.
