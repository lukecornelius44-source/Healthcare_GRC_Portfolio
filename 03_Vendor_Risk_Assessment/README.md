# Third Party Vendor Risk Assessment

**Luke Cornelius | Healthcare GRC Portfolio | Project 3 | Updated December 28, 2026**

[Read the decision memo](Northstar_Vendor_Decision.pdf) · [Open the assessment workbook](Northstar_Vendor_Assessment.xlsx)

**Recommendation. Hold access to live claims. Allow testing with synthetic records only.**

Cedar Vale Claims Services would reconcile payments across Northstar Health Group’s five clinics. The proposed nightly export includes clinical notes, even though Northstar approved only six fields for matching payments. I asked the integration team to remove that column and inspect the revised file for clinical text in other fields.

**Educational simulation.** Both organizations are fictional. The vendor responses, observations and tests are synthetic. No patient or employer records are included.

## How I assessed the vendor

[Project 1](../01_Risk_Assessment) rated vendor breach risk R04 as critical. [Project 2](../02_HIPAA_Gap_Analysis) illustrated how missing evidence can leave a contract review open. I applied those lessons to a new vendor before onboarding.

I compared 15 answers with the case evidence. Eight checks were supported, four had partial support, one showed a gap and two were unverified. Each supported answer earns two points, partial support earns one, and a gap or missing evidence earns zero. The result was **20 of 30 points, rounded to 67%**.

The score measures evidence coverage. Northstar’s fictional policy requires at least 80% and full support for five specific checks before referral to Privacy and Security. These are internal criteria. The workbook never authorizes access.

## Four checks prevent referral

1. **Q01 • Agreement.** The vendor circulated an agreement, but the packet contained only an unsigned draft. I requested an executed copy for counsel to verify.
2. **Q04 • Data scope.** I compared nine possible fields against the six approved fields. Clinical notes were the only extra column. A reviewer must also examine sample values before clearing the check.
3. **Q07 • Privileged access.** The vendor reported complete multifactor authentication coverage. One of eight administrators could still sign in with a password alone. I requested removal of the exception or account, followed by a witnessed test.
4. **Q10 • File transfer.** The test verified the host key and rejected an unknown identity. It did not record session encryption. I requested a redacted test record and evidence that the service refuses unencrypted connections.

The fifth required check, **Q13**, passed because a simulated incident notification reached the designated contact and the team demonstrated escalation to a backup.

## Three additional findings

**Q02** showed a signed hosting agreement. A hosting inventory alone could not establish which other firms process or transmit claims. I requested a complete subcontractor list and applicable agreements. **Q12** had an overdue download alert with no recorded investigation. **Q15** had a backup report without evidence of a successful restore. The **Actions** tab lists owners, target dates and evidence needed for all seven findings.

## Reproduce the decision

Use a copy of the workbook. Each step simulates new evidence and builds on the prior step.

1. Start on **Decision**. The score is 67% with four required checks open.
2. On **Fields**, set D15 to **No**. The score stays at 67% because the sample review is pending. Set C7 to **Passed** to simulate inspecting the revised file. The score increases to 70%.
3. On **Questionnaire**, set H7 to **Supported** to simulate verifying the signed agreement. The score reaches 77%.
4. Set H16 to **Supported** to simulate verifying encrypted transfer. The score reaches 80%. Access stays on hold because the administrator exception remains open.
5. Set H13 to **Supported** to simulate correcting and retesting privileged access. The score reaches 87% and the decision changes to **Refer for review**. Privacy and Security still need to address the remaining findings and document an approval decision before live access.

The **Method** tab explains the assumptions and links to [HHS guidance on business associates](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/business-associates/index.html), [minimum necessary guidance](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/minimum-necessary-requirement/index.html) and the regulatory text.

[← HIPAA gap analysis](../02_HIPAA_Gap_Analysis) · [Portfolio home](../README.md) · [AI governance →](../04_Healthcare_AI_Governance)
