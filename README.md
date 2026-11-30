# Barbara069 / Private Company Comparables Research

**[Open the website](https://barbara069.github.io/Private-Company-Public-Comparables-Search/)** · [Code](code/) · [Latest downloads](https://github.com/Barbara069/Private-Company-Public-Comparables-Search/releases/latest)

This is the single repository for the website, research code, notebook and methodology.

## Sources and downloads

From the latest Release, place `Company_List_for_Interns.xlsx`, `CapitalIQ_560.xlsx` and `Research_Data.csv.gz` beside [Research_Workflow.ipynb](Research_Workflow.ipynb). Pandas reads the compressed CSV directly. The CSV includes permitted provider observations, company research, original evidence/source links, industry and growth records, and the 560 restricted target-input records.

**WRDS-delivered data is excluded everywhere in the active publication pipeline.** Its text, ratios, classifications, identifiers and dependent results must not be reused or relabeled as another source. This also applies to Capital IQ/Compustat data obtained through that service. Independently supplied Capital IQ workbook content has separate provenance. Other data providers remain subject to their own access and redistribution terms; removal of one source does not grant rights to the rest.

Sources retained where independently available include official company websites, SEC disclosures, directly obtained LSEG observations, and the supplied instructor/Capital IQ workbooks. Missing evidence is UNKNOWN. No credentials are committed.

## Methodology

1. [General facets](code/01_General_Facets.md)
2. [Industry facets](code/02_Industry_Facets.md)
3. [Similarity scoring standard](code/03_Similarity_Scoring.md)
4. [Five-year revenue, EBITDA and valuation forecast plan](code/04_Revenue_Growth_Methodology.md)

## Current status

The source policy changed on 15 November 2026. Previous mixed-source candidate baskets and scores remain withdrawn. A new permitted-evidence run reselects candidates for all 560 target inputs, including general and applicable industry facets; lists and scores remain provisional and include abstentions when evidence is insufficient. Surviving excerpts are not automatically semantically verified. A source-backed Netchex indexed scenario prototype is executed; company dollar forecasts and predictive validation remain unavailable.

The website lives in `website/`; canonical code and documentation live in `code/`. The publication guard checks decompressed payloads and evidence references. Original permitted target inputs remain isolated from unrestricted public research.

## Actual private-company pilot

[GrowthCurve eight-company pipeline and methods](code/05_GrowthCurve_Private_Pipeline.md) · [Read the web report](https://barbara069.github.io/Private-Company-Public-Comparables-Search/website/growthcurve-pilot.html). The eight private companies now have website-only research profiles, 58 role-reviewed public candidates (5–10 each), sourced scoring details and SIC-or-UNKNOWN, and company-bound 2027–2031 indexed growth scenarios. The targets’ actual revenue, EBITDA, debt and past financials remain unknown. Conditional EBITDA/valuation sensitivities require explicit assumptions. Source attribution and arithmetic were checked; similarity and forecasting are not calibrated, backtested or an untouched holdout result. The 560-company production results were not overwritten.

## Growth and revenue prototype

[Open the Netchex scenario viewer](https://barbara069.github.io/Private-Company-Public-Comparables-Search/website/forecast-prototype.html) · [Worked source-backed report](code/Netchex_Revenue_Forecast_Prototype.md). The executed five-year revenue index uses reviewed payroll/HCM reference peers and explicit assumptions; actual private-company financials stay unknown. Conditional EBITDA and EV/EBITDA sensitivities are not monetary valuations.
