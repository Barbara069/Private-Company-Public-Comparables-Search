# GrowthCurve: website-only private-company research pipeline

Eight actual private companies · website-only target evidence · updated29 November2026. Financial inputs for the targets are absent. Rankings and five-year index scenarios have been executed; numerical similarity and forecast accuracy remain uncalibrated. The eight companies were refined after observed errors, so this is a development sample, not an untouched holdout.

## Results

| Company | General evidence | Industry evidence | Public comps | Financial peers | Basket weight covered | Illustrative2031 index |
|---|---:|---:|---:|---:|---:|---:|
| TailorMed | 9/32 | 3/8 | 8 | 4 | 48.5% | 149.09 |
| PlanHub | 11/32 | 3/8 | 9 | 3 | 42.7% | 259.41 |
| PureFacts | 9/32 | 3/8 | 6 | 2 | 25.9% | 140.31 |
| Duetto | 10/32 | 3/8 | 5 | 2 | 25.1% | 154.62 |
| Netchex | 9/32 | 3/8 | 10 | 4 | 40.0% | 136.02 |
| Revecore | 8/32 | 2/8 | 5 | 2 | 48.9% | 135.60 |
| Brightway Insurance | 12/32 | 4/6 | 7 | 3 | 42.7% | 270.23 |
| Mistplay | 12/32 | 2/8 | 8 | 4 | 46.7% | 61.65 |

## Target evidence boundary

Only the eight companies’ operating websites enter target facet extraction, industry inference and website signals. No target SEC filings, vendor profiles, financial history, hidden industry classifications, market caps or actual multiples are used. Target revenue, EBITDA, debt and cash are null. GrowthCurve establishes membership only. Exact source wording, URL, retrieval time and record locator are retained. Website publication dates often remain UNKNOWN. Claims are source-attributed, not independently corroborated. Brightway’s detailed page separates founding in2003 from franchising in2008; a FAQ uses2008 as founding. The difference remains documented. Written premium is not revenue.

## Retrieval and review

The retained global reference snapshot has37,205 permitted-description public profiles; it is not a verified current worldwide listing universe. Target-only seller-activity gates are fixed before financial coverage is inspected. Human economic-role review removes false-positive sectors and third-party descriptions. code/review_growthcurve_candidates.py contains the exact reviewed acceptance decisions and code/complete_growthcurve_eight.py the exact website-passage selections. These are transparent human-assisted judgments, not a claim of fully automatic selection or an untouched test result. Retained listing status is dated; current listing/segment scope still needs review.

## Similarity

General facets60%; applicable industry facets40%. Each pair retains all facet scores, evidence, base weights and contributions. Let O be observed positive-weight fields: S=Σ(w*s)/Σ(w), C=Σ(w), support=Σ(w*s)/100. Rank=S*(0.5+0.5*min(1,C/60)). Unknown fields are excluded from observed similarity and lower coverage; no missing value is silently zero. Duplicate target business-model facts are excluded from the general block where the industry block uses exactly the same text. Cosine is semantic text resemblance and explicit-category overlap is rule-based; neither establishes factual agreement or a probability. Industry subweights are normalized importance points from scoring_policy_v3.json. SIC is diagnostic: a different code is allowed with the economic-role difference explained; a shared code is not proof of fit.

## Public financial sources

SEC company-ticker mapping is restricted to supported U.S. RIC suffixes and checked against issuer-name tokens to prevent foreign ticker-prefix collisions. Public-peer companyfacts annual revenue observations use one revenue concept per issuer,300–400-day durations, annual forms, filed by2026-11-29, and fiscal ends2022–2026. The newest retained filing observation for a given period is selected; this may be restated rather than original vintage. Currency, concept, accession and source URL remain attached. Peer Temenos uses the official IFRS primary statements, AppendixII/page6, not ARR or proforma revenue. Other retained LSEG data are separately labeled and dated; local LSEG was unavailable for a new refresh.

## Five-year revenue scenarios

Baseline2026 index100; forecast2027–2031. No target history is backfilled. Selected-peer weights are rank-score squared times a growth-quality factor, normalized over peers with usable financials. At least two independent issuers and20% basket score-weight coverage are required. Lost basket weight and excluded peers are shown. Historical log-growth anchors use recent annual changes; applicable retained management guidance is source-dated and used only for the correct peer/period. No ARR, booking or client campaign uplift is substituted for revenue. Fiscal/calendar alignment assumes uniform within-year activity. Unavailable future years fade toward the selected-peer median with persistence0.6.

Target website signals describe observed products, operating expansion or context; they have zero base log-growth uplift unless a calibrated numerical mapping exists (none is claimed here). Bear/bull sensitivity uses empirical peer log-growth dispersion, opportunity/risk scaling and a two-year half-life. Acquisition/disposal exposure is flagged from retained peer passages, not treated as a completed organic-growth audit. A declining or rapidly growing index reflects the chosen public-peer extrapolation, not a validated assertion about the private company.

## EBITDA and valuation

Absolute private revenue, EBITDA, EV and equity value remain UNKNOWN. The website allows explicit conditional EBITDA margins and public-equivalent EV/EBITDA assumptions. Conditional EBITDA per100 baseline revenue=index*margin; adjusted multiple=assumed public multiple*(1-enterprise adjustment); conditional EV=conditional EBITDA*adjusted multiple. Adjustments are sensitivities, not measured private discounts or equity DLOM; they never reduce revenue. No source-backed company-specific EV/EBITDA forecast is claimed when the private baseline and validated multiple set are unavailable.

## What is completed versus unvalidated

All eight have populated research profiles,5–10 reviewed-role public candidates with numerical scoring/evidence, SIC-or-UNKNOWN, website signals, sourced peer financial histories and executed five-year indexed scenarios. Unreported facets and private financials remain UNKNOWN. Forecast calibration, untouched holdout performance, a full-industry regression forecast, full organic-growth adjustment and actual private valuation have not been established.


## Reproduce

Use Python with numpy/scipy/scikit-learn, requests, and sentence-transformers installed. Start from the repository root. Frozen website inputs are retained in website/data/growthcurve_test_extended_test_inputs.json.gz. Run:

```sh
python code/complete_growthcurve_eight.py
python code/rebuild_permitted_comparables.py --inputs outputs/growthcurve_complete_20261129/reviewed_inputs.json.gz --reviewed-target-features outputs/growthcurve_complete_20261129/reviewed_features.json.gz --max-candidates 60 --output-prefix growthcurve_completed_ --cache outputs/permitted_rebuild_20261115/cache
python code/review_growthcurve_candidates.py
python code/download_growthcurve_peer_facts.py
python code/build_growthcurve_complete_bundle.py
python code/publish_growthcurve_complete_report.py
python code/test_growthcurve_completed.py
```

The published bundle and CSVs preserve the displayed snapshot without new network requests. Public qualitative scores for this mode use primary business descriptions only; other automatically extracted regulatory/accounting/news paragraphs are withheld. Financial SEC data do not independently corroborate every qualitative facet. Industry display includes applicable diagnostic fields even when they carry no scoring weight. A later data refresh can alter numbers; original filing vintage is not claimed.

## Website-specific growth factor alternatives — 30 November 2026

The peer baseline is the weighted geometric mean of usable selected-peer annual growth factors. It is not an equal-weight top-ten mean, and selected candidates include adjacent business models rather than only direct competitors. Source-dated forward guidance is used where available; most missing forward years are historical extrapolations.

An additional website-growth-factor panel now shows a separate analyst sensitivity. It preserves the original peer baseline. For forecast year h, delta_h=(initial percentage points /100)×2^(-(h−1)/2); adjusted growth=peer growth+delta_h. Compound adjusted annual growth to obtain revenue levels. These are percentage-point adjustments, not multiplicative percentages of peer growth.

| Target | Initial optional adjustment | Evidence judgment |
|---|---:|---|
| TailorMed | +0.5pp | Expanded relief offering; timing, adoption and incremental paid demand unknown. Small opportunity sensitivity only. |
| Mistplay | +0.5pp | Third-party distribution channel; audience reach does not establish conversion or revenue. Small opportunity sensitivity only. |
| Brightway | 0pp | 2025 acquisition precedes baseline; do not double-count as future organic growth. |
| Revecore | 0pp | 2025 growth is historical; client recoveries and automation are not target revenue. |
| PlanHub, PureFacts, Duetto, Netchex | 0pp | Selected passages describe capabilities rather than a quantified incremental future revenue driver. |

0.5pp and the two-year half-life are explicit analyst assumptions, not fitted effects or website-reported numbers. Undated signals cannot establish an event start date; application from 2027 is hypothetical. Positive signals may already be embedded in peers. The zero-adjustment peer baseline remains primary until a target-minus-peer operating bridge or restricted-input calibration supports another choice. Negative signals must receive symmetric review rather than only searching for upside. Stronger future estimates require event dates, net new paying demand, recognition schedules, baseline inclusion and source-backed units/prices.

Download `website/data/GrowthCurve_Website_Growth_Factors.csv.gz` for every factor, exact source text, links and derivation. Run `python code/add_website_growth_factors.py` after rebuilding the bundle to refresh this CSV. No target financials or external target sources are introduced.

## Bounded revenue disclosure review — 30 November 2026

Reviewed 16 listed official pages across eight targets, using website-restricted search discovery and direct page reads. No dated company annual revenue amount was found in this bounded set. This is not an exhaustive site/archive search and does not prove nondisclosure. The exact reviewed URLs and short source excerpts are retained in `website/data/growthcurve_revenue_disclosure_audit.json` and `GrowthCurve_Revenue_Disclosure_Review.csv.gz`. Third-party estimates discovered in search were excluded from inputs.

Revecore discloses 2025 new-business and client-service expansion indicators, not an identified total company revenue growth rate. Mistplay’s Audience Network announcement is dated 13 May 2026; reach and acquisition-expanded users are not revenue. Netchex’s Mesh page identifies Spring 2026 early access. PlanHub’s official page confirms its Inc. ranking but does not supply an annual revenue amount or the external profile’s numerical growth rate. Client case-study revenue belongs to the client. Fees processed, premium placed, patient aid and client collections are not target revenue.

The existing forecast cutoff and numerical paths are unchanged. New audit observations are a current research overlay, not historical model inputs or validated growth coefficients. Run `python code/refine_revenue_disclosure.py` after rebuilding to regenerate the audit CSV.
