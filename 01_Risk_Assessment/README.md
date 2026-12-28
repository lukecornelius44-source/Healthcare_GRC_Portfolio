# Healthcare Cybersecurity Risk Assessment

**Luke Cornelius | Healthcare GRC Portfolio | Project 1 | Updated December 28, 2026**

*Version 1.1 · Educational simulation*

![Dashboard preview](Dashboard_Preview.png)

## Scenario
Northstar Health Group is a fictional outpatient healthcare organization with five clinics, 500 employees and 50,000 patients. The assessment covers 10 assets: the electronic health record (EHR), Microsoft 365, vendor services, workforce endpoints, connected medical devices, the backup platform, AI tools, the identity directory, the patient portal and the clinic network. All assumptions are synthetic; no actual patient or employer data is used.

## Objective
Identify risks to confidentiality, integrity and availability of electronic protected health information (ePHI), prioritize treatment and document recommendations.

## Deliverables

| File | Purpose |
|---|---|
| [Healthcare_GRC_Executive_Summary.pdf](Healthcare_GRC_Executive_Summary.pdf) | One-page summary for leadership: priority findings, recommended investment and the decision requested |
| [Healthcare_GRC_Risk_Management.xlsx](Healthcare_GRC_Risk_Management.xlsx) | Working risk workbook (seven sheets, listed below) |
| [Risk_Register.csv](Risk_Register.csv) | Export of the Risk Register, with asset names joined from Asset Inventory for readability on GitHub |
| [Dashboard_Preview.png](Dashboard_Preview.png) | Image of the workbook dashboard |

### Workbook sheets

| Sheet | Contents |
|---|---|
| Dashboard | Headline metrics, projected reduction, target tolerance count, likelihood and impact heat map, inherent versus target score chart |
| Risk Register | 15 risks with likelihood, impact, inherent score, existing controls, treatment decision, target score, validation evidence and individual likelihood and impact rationales |
| Methodology | Scoring scale, rating thresholds, risk tolerance, assessment date, framework sources and revision history |
| Asset Inventory | 10 assets with data classification, owner and criticality |
| Control Mapping | Candidate mappings of each risk to NIST CSF 2.0 and HIPAA Security Rule citations, with the evidence and proposed validation criteria needed to show effectiveness |
| Remediation Tracker | 15 treatment actions with owner, due date, estimated cost, status and schedule |
| Risk Acceptance | Tolerance check and approval log; no risks are accepted |

## Key results (baseline, before validation)

* 15 risks identified: 12 rated critical and 3 high before controls
* Mean score is projected to fall from 15.67 to 7.93 after treatment (49.4%); this is a planning estimate, not a measured result
* Illustrative treatment budget of $184,000 in four phases, due January 5 through March 6, 2027
* 11 of 15 target scores remain above the risk tolerance of 7 and require escalation
* No risks have been accepted and no treatments have been validated

## Methodology
1. Inventory assets and identify threats and vulnerabilities.
2. Estimate inherent likelihood and impact on a scale of 1 to 5, before controls.
3. Multiply likelihood by impact. Scores of 1 to 3 are low, 4 to 7 moderate, 8 to 14 high and 15 to 25 critical.
4. Document existing controls separately from proposed controls.
5. Estimate current residual risk only when existing control effectiveness is supported; otherwise mark unknown. Estimate target residual risk after proposed controls, pending validation.
6. Assign a proposed risk owner, treatment action and validation evidence.

Likelihood: 1 rare, 2 unlikely, 3 possible, 4 likely, 5 almost certain. Impact: 1 negligible, 2 minor, 3 moderate, 4 major, 5 severe (including potential patient safety or major care disruption).

## Using the workbook
* Blue cells are inputs. Ratings, dashboard figures, heat map and chart recalculate from them.
* Rating thresholds and the risk tolerance are set on the Methodology sheet; the colors follow them.
* Schedule status on the Remediation Tracker is measured against the assessment date on the Methodology sheet (cell B5), not the computer's clock, so the baseline stays stable. Change that date to roll the simulation forward and see actions become overdue.
* If you edit the Risk Register sheet, re-export `Risk_Register.csv` so the two stay in sync.

## Revision history

* Version 1.0: Initial assessment with 15 risks and seven workbook sheets.
* Version 1.1: Added leadership metrics, likelihood and impact rationales, and proposed control validation criteria. Original scores, treatment estimates and deadlines remain unchanged.

## References
* [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
* [HHS HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/laws-regulations/index.html)
* [HHS Risk Analysis Guidance](https://www.hhs.gov/hipaa/for-professionals/security/guidance/guidance-risk-analysis/index.html)

## Limitations
This qualitative scoring model is a project assumption, not a scoring method mandated by NIST or HIPAA. Framework mappings are illustrative. All data, costs, deadlines and scores are synthetic. No compliance determination or actual control testing has been performed.

[Portfolio home](../README.md) · [HIPAA gap analysis →](../02_HIPAA_Gap_Analysis)
