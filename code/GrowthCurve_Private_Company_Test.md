# GrowthCurve website-only private-company test

{
  "test_date_local": "2026-11-29",
  "portfolio_url": "https://www.growthcurvecapital.com/portfolio",
  "portfolio_scope": "8 platform names plus 8 separately identified acquired-business test cases; not 16 independent current companies",
  "targets": 16,
  "platform_targets": 8,
  "addon_or_acquired_business_cases": 8,
  "candidate_pairs": 60,
  "targets_with_candidates": 7,
  "audit_counts": {
    "PARTIAL": 23,
    "SUPPORTED": 10,
    "UNKNOWN": 465,
    "REJECT": 42,
    "UNRESOLVED": 1
  },
  "all_pair_rows": 2867,
  "unique_public_candidates": 1895,
  "unique_candidates_with_sic": 261,
  "unknown_sic": 1634,
  "financial_inputs": "NONE",
  "verdict": "Pipeline executes but fails unattended semantic extraction and routing; candidate rankings are diagnostic, not approved."
}

## Cross-SIC policy

SIC is diagnostic metadata, never a hard eligibility gate. Use only website-derived target industry hypotheses. Compare products, paying customer, revenue model, value chain and segment activities. Report candidate SIC and source, leave unavailable codes UNKNOWN. Different codes do not automatically imply a bad comp; the same code does not prove fit. Software serving finance or healthcare must not be classified as the customer industry.

## Semantic audit

All extracted general and industry fields were reviewed. SUPPORTED means the website supports the attributed claim, not independent verification. PARTIAL, REJECT and UNRESOLVED are not approved matching inputs. Raw automatic scores are retained for diagnosis only; no repaired ranking is claimed. Netchex inherited Transamerica text; Duetto inherited executive career text; Brightway routed to underwriting. These failures require entity attribution and routing fixes before production use.

## Files

- website/growthcurve-pilot.html: all target results and populated-facet audits.
- website/data/GrowthCurve_Facet_Audit.csv: every general facet including unknowns and extracted industry fields.
- website/data/GrowthCurve_Public_Comps.csv: all 60 diagnostic candidates.
- website/data/All_Public_Comp_SIC.csv.gz: all existing result pairs plus pilot; source status and UNKNOWN are explicit.

SEC refresh was HTTP-blocked and local LSEG proxy unavailable; retained SEC/workbook metadata coverage is incomplete. Workbook SIC is separately marked unverified. No TRBC-to-SIC fabrication.
