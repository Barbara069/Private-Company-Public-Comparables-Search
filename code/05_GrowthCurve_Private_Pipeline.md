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
