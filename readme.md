# Southern Miss: where the money comes from and goes

[Read the report]([https://github/results/USM_report.html](https://sambhavpyakurel.github.io/Tuition_Dollars/github/results/USM_report.html)) · [Check its sources]([https://github/results/USM_source_guide.html](https://sambhavpyakurel.github.io/Tuition_Dollars/github/results/USM_source_guide.html))

USM-only comparisons for FY2019, FY2021 and FY2022–FY2025. The report explains overall university income and spending, with more detail on athletics. It uses USM's own reports, not Knight-Newhouse data.

## Files

- `index.html` opens the main report.
- `results/USM_report.html` is the reader-facing report.
- `results/USM_source_guide.html` traces report figures to PDF pages, rows and columns, with formulas for calculations. It does not trace every figure in every original PDF.
- `results/reading.css` and `results/reading.js` provide shared styling, search, navigation and print behavior. Keep these beside the HTML files.
- `data/report_tables.csv` contains the displayed financial table cells, including rounded amounts and percentage shares. Values are display strings, not a new accounting dataset.
- `data/athletics_season_comparison.csv` contains the 70 displayed sports records: ten sports across 2019–2025, with official season labels, source URLs, retrieval dates and source-page hashes.
- `data/university.csv`, `athletics_auxiliary.csv` and `transfers.csv` contain the original-precision input rows cited in the source guide. They are report-specific subsets, not the complete analysis datasets.
- `data/enrollment.csv` contains the enrollment inputs and the verified FY2023 athlete count.
- `usm_sources/` contains the 13 original financial, enrollment and EADA PDFs used by the report and guide. `sources.csv` records their URLs and SHA-256 hashes. The PDFs are unchanged and contain more detail than the presentation uses.

## Reading the numbers

- Financial years end June 30. Figures are actual reported results in nominal dollars, not planned budgets or inflation-adjusted amounts.
- The displayed sports table covers every season from 2019 through 2025, separately from financial years. Fall sports use the fall year; basketball and tennis use the year the season ends. Soccer and volleyball’s 2020 column uses the 2020–21 COVID season. Full-season records include postseason. Spending and performance together do not establish causation.
- Current-fund totals are not the university's complete capital, debt or consolidated financial statements.
- Athletics is already part of university spending. All-current-fund athletics, auxiliary athletics and EADA are different, overlapping measures. Do not add or mix them.
- The athletics funding schedule combines tuition and fees. It does not separate their amounts or identify the original source of every university transfer.
- University-wide “Institutional Support” means administration, not support given to athletics.
- Spending declines do not prove that funds moved to athletics or that federal policy caused a decline.
- Source-defined categories are preserved. Some FY2021/FY2022 totals are calculated from four fund columns where the printed total is blank; derivation notes identify these cases.
- Detail rows and totals overlap. Never sum every row in an input CSV. The report retains source rounding differences rather than inventing adjustments.
- “Source line” in older CSVs refers to an extraction. Use the guide's PDF page, exact row and column; its numbered excerpts are not official PDF line numbers.
- Spending per student is a ratio using fall enrollment, not the cost of teaching one person. The athlete ratio uses a different EADA scope and covers FY2023 only.

## Open, print or publish

Open `index.html` in a browser. No installation, build or internet connection is needed for the HTML, local data or PDFs. For GitHub Pages, publish this folder's contents as the site's root. Printing expands the report's explanatory sections; the source guide offers an option to include all PDF text excerpts.

This package contains no private analysis exports or authoring tools. Changes to the financial analysis should be checked against the originals before updating the published HTML.
