# Contributing

Contributions should preserve the tutorial-first and scientifically careful
scope of the repository.

1. Open an issue describing the biological question and proposed figure.
2. Add or update a deterministic teaching dataset.
3. Put reusable plotting logic in `bioviz_plotly/`.
4. Add validation and semantic tests, not only screenshot checks.
5. Update the notebook, README gallery, and documentation.
6. Run `python -m ruff check bioviz_plotly scripts tests`, `python -m pytest`,
   and `python -m mkdocs build --strict`.

Do not add confidential, identifiable, or unpublished experimental data.
