USM VERSUS USM: FY2019, FY2021, FY2022–FY2025

OPEN results/USM_report.html. It works offline, with embedded charts and exact
rounded-dollar tables immediately below each chart. Expand the growth-rate and
central-athletics-cost sections for detail. No Knight-Newhouse data is used.

REBUILD
    python -m pip install -r requirements.txt
    python analyze_usm.py
The one Python script reads five cited input CSVs and writes the HTML report,
yearly_summary.csv, and changes.csv. Source extraction is curated in the CSVs;
the script rebuilds the analysis, not the original PDF transcription.

FILES
 data/university.csv           Actual current-fund revenue and expenditures
 data/athletics_auxiliary.csv  Official auxiliary athletics sources and uses
 data/transfers.csv            Official fund transfers (positive = outflow)
 data/foundation.csv           Separate Foundation activity, FY2022–FY2025
 data/enrollment.csv           Fall headcounts and one verified athlete count
 usm_sources/                  Only supporting USM PDFs plus source/hash register
 results/                      One report and two analysis CSVs

ACCOUNTING AND COMPARISON RULES
Fiscal years run July–June. FY2019 is the pre-COVID comparison; FY2021 provides
COVID context. FY2022 can still reflect pandemic effects. FY2020 is omitted,
not filled with zero. All money is nominal; no inflation adjustment is made.
Changes are actual expenditure changes, not proof of approved budget cuts.

University totals use USM current funds consistently, not consolidated GASB
operating expenses, cash disbursements, or all-funds capital/debt expenditures.
Athletics is already included in university totals. The all-current-fund
intercollegiate athletics line differs from auxiliary athletics and from EADA.
Never add these overlapping scopes. Institution-wide Institutional Support
means administration, not institutional support paid to athletics.

The source-defined categories are retained. The FY2024 abbreviation 'Education
Depts' is displayed as 'Education Departments' to align the same revenue line.
The main unit ranking explicitly sums exact matching names across seven source
functions (excluding scholarships and auxiliaries); it does not infer a parent
school or merge different names. Function-specific comparisons remain available.
Names can be truncated or reorganized; disappearance is not treated as zero.
Duplicate same-name accounts within a function/year are added. Detail, subtotal
and grand-total rows overlap: NEVER sum all rows of university.csv.

FY2021 and FY2022 have blank printed department-total cells. Those totals are
computed from the four source fund columns and marked in total_derivation.
Other sparse cells were aligned spatially to the source columns. Source row
numbers and physical PDF pages are supplied in financial input CSVs.

RECONCILIATION AND SOURCE LIMITS
The nine function totals plus the compensated-absence adjustment reconcile to
reported expenditure within $2. FY2019 has no separate adjustment in Schedule
II. Revenue categories reconcile within $3. Direct sport accounts plus central
athletics accounts reconcile to the athletics subtotal within $10 of rounding.
FY2019 source amounts include cents; charts/tables round dollars, CSVs retain
cents. Fund columns and published totals sometimes differ due to rounding.

FY2025 TOTAL GRANTS (an expense subtotal) has an internal discrepancy of
$5,504,578 between fund columns and its printed total. The report uses final
TOTAL SCHOLARSHIPS instead. FY2024 Int'l Student & Scholar Serv. prints zero
total alongside a negative $875 fund/fringe figure; the source is retained.
Auxiliary comparisons are affected by internal-service/indirect-cost adjustments
in FY2023 and FY2025. Work-study adjustments also affect subtotal comparisons.

ATHLETICS AND DONATIONS
Tuition and Fees Allocated is one combined source label: the reports do not
support a separate tuition/fee split. Sales/services 'Other' cannot be split
into tickets, media rights, guarantees, etc. with these schedules. Sport accounts
exclude centrally recorded scholarships and shared costs; no allocation is
invented. Foundation contributions can include pledges and noncash gifts.
Foundation revenue is not additional university revenue, and Foundation gifts
are not automatically athletics gifts. Its comparison is FY2022–FY2025 only;
athletics Private Gifts is available for all six main years.

Named athletics transfers identify the General Fund as the source, not a
specific academic department or tuition-versus-state-support source. The
residual between Schedule IV net transfers and named Schedule XIII transfers
is arithmetic only and can be negative. No identified transfer from Research
or Student Services to Athletics is established by these reports.

ENROLLMENT / PER HEAD
FY2019 uses fall 2018; FY2021 uses fall 2020; FY2022–2025 use fall 2021–2024.
These are fall headcounts, not annual FTE. Athletes are included in total
students. Institution-wide expenditure divided by headcount is not the cost
of educating a non-athlete; separate non-athlete expenditure is unavailable.
FY2025 CDS enrollment was read from page 5 PDF widget values (EN_TOT _N = 13170,
EN_TOT_UG_N = 10193, EN_TOT_GRAD_N = 2977). Some PDF renderers show blank cells;
the underlying form values are present. Other CDS years use printed B1 totals.
The 2022 CDS contains stale 2021–2022 headers on some pages; its B1 reporting
date is October 2022, so its headcount belongs to FY2023.

The USM-hosted '2024 EADA Report' covers July 1, 2022–June 30, 2023 (page 1).
Page 2 reports 213 + 138 = 351 unduplicated athletes; page 8 reports $27,676,039
in expense. The report notes seven male basketball practice players. Published
counts are used without an invented adjustment. Athlete per-head expense is
shown for FY2023 only, using EADA's own numerator and denominator. Counts for
other years were not located; they are missing, not zero or carried forward.

FEDERAL FUNDING
Research's Restricted Fund is not synonymous with federal funding. USM's notice
at https://www.usm.edu/arts-sciences/graduate-student-awards-funding.php says it
canceled the 2024–25 CAS graduate research grant competition due to uncertainty
about federal funding. This is evidence for that specific decision, not a
quantified explanation of the $12.94M FY2025 research decline. FY2025 straddles
the January 2025 change of administration. Grant cancellations, project dates
and transaction records are needed to identify the cause of broader changes.

GROWTH
Percentage change = (ending / starting - 1) * 100. Missing, nonpositive baseline
or negative endpoint values have no reported percentage. FY2019–2021 is a
two-year interval; FY2019–2025 CAGR uses six years. The changes CSV contains
all selected-year values, dollar differences, annual changes where adjacent
years exist, period changes and CAGR. Per-head rows express dollars per student.
'—' in the report means not available, not zero.
