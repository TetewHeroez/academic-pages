# Teosofi Hidayah Agung | Academic Portfolio

I am a master's student in mathematics at Institut Teknologi Sepuluh Nopember. My academic interests are analysis and algebra.

[Visit the site](https://tetewheroez.github.io/academic-pages/) · [ORCID](https://orcid.org/0009-0000-6049-5496)

## Explore the site

- Education, scholarships, and awards. [Profile](https://tetewheroez.github.io/academic-pages/en/)
- Teaching assistantships in Calculus and Algorithms and Computer Programming. [Teaching](https://tetewheroez.github.io/academic-pages/en/teaching/)
- Projects from my pinned GitHub repositories. [Portfolio](https://tetewheroez.github.io/academic-pages/en/portfolio/)
- My curriculum vitae in an embedded PDF viewer. [CV](https://tetewheroez.github.io/academic-pages/en/cv/)

The site is available in English, Indonesian, and Japanese. Use **EN / ID / JP** in the header to switch languages.

## Run locally

Install Ruby with Bundler and Node.js with npm. Run these commands from the repository root.

```sh
bundle install
npm install
npm run build:js
bundle exec jekyll serve --host localhost --port 4000
```

Open the [local preview](http://localhost:4000/academic-pages/). Restart Jekyll after editing `_config.yml`. The CV menu appears in the preview when a PDF is available at `files/cv.pdf`.

## Update the content

- Site identity, profile photo, and sidebar links are configured in [`_config.yml`](_config.yml).
- Pages for all three languages are in [`_pages/`](_pages/). The English profile text is in [`_includes/home-en.md`](_includes/home-en.md).
- Teaching entries and project details are in [`_teaching/`](_teaching/) and [`_portfolio/`](_portfolio/).

## Deployment

GitHub Actions builds the Jekyll site and deploys it to GitHub Pages when changes are pushed to `master`, on a daily schedule, or when triggered manually. Each build refreshes the pinned projects and their descriptions and retrieves the CV PDF using credentials stored in Actions Secrets. [Deployment workflow](.github/workflows/jekyll.yml)

The site uses the [Academic Pages theme](https://academicpages.github.io/). The template license is available in [LICENSE](LICENSE).
