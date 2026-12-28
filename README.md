# Luke Cornelius | Healthcare GRC

I’m a Management Information Systems student at Metropolitan State University with experience in healthcare operations and pharmacy services. I expect to graduate in May 2027 and am preparing for CompTIA Security+.

## Four case studies at Northstar Health Group

These projects explore governance, risk and compliance at a fictional network of five outpatient clinics. I use synthetic data throughout. No patient or employer records are included.

### [01 · Cybersecurity risk assessment](01_Risk_Assessment)

I scored **15 risks across 10 assets** and mapped proposed controls to NIST CSF 2.0 and the HIPAA Security Rule. Even if the controls worked as planned, 11 risks would still exceed Northstar’s tolerance and need leadership review.

[Executive summary](01_Risk_Assessment/Healthcare_GRC_Executive_Summary.pdf) · [Excel dashboard](01_Risk_Assessment/Healthcare_GRC_Risk_Management.xlsx) · [Risk register](01_Risk_Assessment/Risk_Register.csv)

### [02 · HIPAA Security Rule gap analysis](02_HIPAA_Gap_Analysis)

As part of 18 safeguard checks, I reviewed eight employee departures. One account was still enabled **123 hours after departure**. I recommended revoking access immediately and checking the logs to see whether anyone used the account to view patient records.

[Executive summary](02_HIPAA_Gap_Analysis/Northstar_Executive_Summary.pdf) · [Excel assessment](02_HIPAA_Gap_Analysis/Northstar_HIPAA_Gap_Analysis.xlsx)

### [03 · Third party vendor risk assessment](03_Vendor_Risk_Assessment)

A billing vendor said all administrators used multifactor authentication. I found that **one of eight administrators** could still sign in with a password alone. I recommended withholding access to live claims.

[Decision memo](03_Vendor_Risk_Assessment/Northstar_Vendor_Decision.pdf) · [Excel questionnaire](03_Vendor_Risk_Assessment/Northstar_Vendor_Assessment.xlsx)

### [04 · Healthcare AI governance](04_Healthcare_AI_Governance)

I used the NIST AI Risk Management Framework to assess a proposed scheduling assistant. My revised Python rules matched policy in **all 16 synthetic cases**. I recommended holding the pilot until staff could also verify the accuracy of the drafts.

[Decision memo and staff policy](04_Healthcare_AI_Governance/Northstar_AI_Policy.pdf) · [Excel assessment](04_Healthcare_AI_Governance/Northstar_AI_Governance.xlsx) · [Python simulation](04_Healthcare_AI_Governance/ai_control_test.py) · [Verification tests](04_Healthcare_AI_Governance/test_ai_control.py)

## Risk dashboard

The Excel dashboard compares each risk’s initial score with its target. The projected 49.4% reduction in the average score assumes the proposed controls work as planned.

![Northstar risk dashboard showing the distribution of 15 risks by likelihood and impact and comparing initial scores with treatment targets](01_Risk_Assessment/Dashboard_Preview.png)

*Updated December 28, 2026* · [MIT License](LICENSE)
