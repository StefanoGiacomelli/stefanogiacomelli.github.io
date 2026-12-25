# Stefano Giacomelli · Portfolio

[Live website](https://stefanogiacomelli.github.io/) · [CV files](data/) · [Editable content](site/content/) · [Deployment history](https://github.com/StefanoGiacomelli/stefanogiacomelli.github.io/actions/workflows/portfolio.yml)

This bilingual portfolio brings together research, audio software, and electroacoustic music. Each push to `main` runs the [GitHub Pages workflow](.github/workflows/portfolio.yml). It builds the site from the files in this repository and publishes the result without committing generated files. No personal access token or separate CV repository is required.

## Update the CV

**Everything in [data/](data/) is public**, including source comments and Git history. Review the files before pushing. The website reads the LaTeX and BibTeX sources and offers the exact PDF you approved locally.

| File | Purpose |
| --- | --- |
| [main.tex](data/main.tex) | Research projects, descriptions, artistic activities, awards, and publication categories |
| [publications.bib](data/publications.bib) | Publications, datasets, authors, and DOIs |
| [Academic_CV.pdf](data/Academic_CV.pdf) | [Full CV download](https://stefanogiacomelli.github.io/data/Academic_CV.pdf) |
| [cnr_ispc.png](data/cnr_ispc.png) and [disim_univaq.png](data/disim_univaq.png) | Institutional logos |

### From a local clone

Use Python 3.12 or later and Node.js. Compile and review the PDF in your external CV folder. Update your local clone, then run these commands from the repository root, replacing the example path with your CV folder.

```sh
python3 site/import_cv.py "/path/to/your/CV"
git status --short
git diff -- data/main.tex data/publications.bib
```

The [import script](site/import_cv.py) clears the `cvphone` and `cvemailcnr` values in a temporary copy, tests the build, and copies the five files into `data/`. It leaves the original files and PDF unchanged. Review all other personal details, comments, and links yourself. The script runs entirely on your computer.

Commit the sources and the corresponding PDF together.

```sh
git add -- data/main.tex data/publications.bib data/Academic_CV.pdf data/cnr_ispc.png data/disim_univaq.png
git commit -m "Update CV and reviewed PDF"
git push origin main
```

### From GitHub

Open [data/](data/) and select **Add file → Upload files**. Prepare a public copy of the LaTeX source first. Clear the values of `cvphone` and `cvemailcnr` manually. Information hidden in the PDF may still appear in the source. Upload the changed files together in one commit to `main`. Keep ZIP archives and external workflow folders out of the upload.

The build stops if a source update is newer than the PDF in Git history. This check cannot verify that you compiled the PDF from those exact sources. Check the [workflow logs](https://github.com/StefanoGiacomelli/stefanogiacomelli.github.io/actions/workflows/portfolio.yml) for missing translations or logos.

## Edit the website

Make editorial changes in [site/content/](site/content/). The generator preserves these files across CV updates.

| File | What to edit |
| --- | --- |
| [intro.json](site/content/intro.json) | Headline, current roles, and introductions to software and music |
| [bio.en-US.txt](site/content/bio.en-US.txt) and [bio.it.txt](site/content/bio.it.txt) | Six paragraphs per language, separated by blank lines |
| [repositories.json](site/content/repositories.json) | Featured GitHub projects, descriptions, and display order. Use the repository name for `slug` and the BibTeX key for `paper`. |
| [projects.json](site/content/projects.json) | Logos, affiliations, and links keyed by full project title. Descriptions come directly from the CV. |
| [events.json](site/content/events.json) | Display titles, order, categories, and Italian credits. Match each event by name and date. Use `live`, `inst`, or `rec` for concerts, installations, or productions. |
| [awards.json](site/content/awards.json) | Bilingual descriptions keyed by award title. Review these when a title changes in the CV. |

New entries without editorial details use the original English text from the CV. Unclassified events appear under **All**. The generator omits missing logos and reports them in the build log.

Choose featured publications in the `starred` list in [make.py](site/make.py). Assign categories with `\addtocategory` in [main.tex](data/main.tex). [identity.py](site/identity.py) maps publication venues to logos and defines profile links.

## Preview locally

```sh
python3 site/build.py
python3 -m http.server 8000 --directory site/dist
```

Open [localhost:8000](http://localhost:8000). To update the bundled GitHub statistics, run `python3 site/refresh.py` before building. The page uses the bundled counts when GitHub is unreachable.

## Design and deployment

The [page template](site/body), [assembler](site/assemble.py), and [identity settings](site/identity.py) define interface text and links. The [animation code](site/newfx) and [interaction logic](site/interaction.js) control motion and filtering. The styles are in [style](site/style), [extra.css](site/extra.css), and [polish.css](site/polish.css). See [logo sources](site/logos.txt) and the [Octicons license](site/oct-license) for attribution.

Keep **Settings → Pages → Source** set to **GitHub Actions**. The workflow publishes only the generated page, the reviewed PDF, and redirects from `music.html` and `publications.html` to the corresponding sections. To redeploy manually, select **Actions → Build portfolio and publish Pages → Run workflow** on `main`.
