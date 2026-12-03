# University service operations analytics
Independent, AI-assisted portfolio demonstration inspired by university service operations. All data are synthetic; this is not an official TWU, Embark or TransLink project and contains no institutional records.

## Business question
How can service managers monitor demand, resolution performance and data quality across service categories?

## Quick start
Requires Python 3.9+; no external dependencies. Run `python build.py` from the repository root. Open `index.html` in a browser. The build regenerates CSV data, executes SQLite SQL, verifies expected record counts and produces a standalone interactive dashboard.

## Architecture
Synthetic source CSVs → SQLite staging → quality audit → deduplicated relational model → KPI views → CSV exports and HTML dashboard.

- `data/`: generated raw records and service lookup.
- `sql/`: schema, validation and transformation queries.
- `outputs/`: clean requests, KPI exports and issue log.
- `docs/model.md`: conceptual, logical and physical models, dictionary and lineage.
- `docs/powerbi.md`: optional Power BI implementation instructions; no PBIX is included.

## Findings and caveats
The seeded example contains 1,204 raw rows and 1,200 valid requests after removing one duplicate and three invalid records. Five issue flags are recorded because both copies of the duplicated ID are flagged. Open requests are excluded from average resolution and satisfaction calculations. Randomly generated data cannot support real-world operational conclusions. The validation rules target the deliberately injected defects, not every possible production defect.

## Publish
Create a public GitHub repository, upload the contents of this directory, then enable Settings → Pages → Deploy from a branch → main / root. Open the URL shown by GitHub Pages. Review the implementation before representing it on a resume. Describe your own contributions accurately.
