# HIPAA Security Compliance Gap Analysis

**Luke Cornelius | Healthcare GRC Portfolio | Project 2 | Updated December 28, 2026**

[Read the executive summary](Northstar_Executive_Summary.pdf) · [Open the Excel workbook](Northstar_HIPAA_Gap_Analysis.xlsx)

One former employee’s account was still enabled 123 hours after departure. Could that person still open patient charts? I followed up on risk R12 from [Project 1](../01_Risk_Assessment) by comparing departure records with account status and identifying which logs would help answer that question.

**Educational simulation.** Northstar Health Group is a fictional provider with five outpatient clinics. All evidence is synthetic. This exercise covers selected HIPAA Security Rule safeguards and makes no determination about an actual organization’s compliance.

## What I found

I reviewed 18 checks across administrative, physical and technical safeguards. Two showed gaps, eight showed partial implementation, three needed more evidence and five were supported by the sample.

The two gaps could disrupt care. A test restore recovered charts without their attachments. Two clinics had downtime forms but lacked a procedure for retrieving electronic records during an emergency. I recommended adding the missing attachments to backups immediately and running a retrieval drill at both clinics.

I also kept missing evidence separate from a failed test. For example, an inaccessible contract archive left one vendor agreement unverified. The next step is to retrieve the signed agreement and review its terms.

## Worked example • Former employee access

I compared eight departure records with directory account status and disablement times. Northstar’s fictional policy allows four hours. That threshold is an internal assumption for this exercise.

1. Six accounts met the target, including one disabled exactly four hours after departure.
2. Case EX04 took seven hours, exceeding the target by three hours.
3. Case EX08 remained enabled 123 hours after departure at the review cutoff.

I rated the sample **Partial** and recommended immediate action. The identity team should disable the remaining account, revoke active sessions and check for separate access to the electronic health record. The privacy team should review activity after departure before drawing conclusions about patient data exposure.

To verify the fix, I would confirm account and session closure, document the activity review and repeat the timing test for the next eight departures.

## How to review the workbook

Start with **Summary**. Follow risk R12 to check A04 in **Assessment**, inspect the eight records in **Access test**, then find A04 in **Action plan** for the owner and verification criteria.

In a copy of the workbook, change the limit in cell C6 of **Access test** from 4 to 8. EX04 now meets the revised target. EX08 remains enabled. Changing the threshold can improve a metric while leaving the most urgent exposure unresolved.

**Method** explains the rating criteria and links to the [HHS summary of the Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/laws-regulations/index.html) and the regulatory text. The access test uses [45 CFR § 164.308(a)(3)(ii)(C)](https://www.law.cornell.edu/cfr/text/45/164.308). The remaining checks use fictional observations described in the workbook.

[← Risk assessment](../01_Risk_Assessment) · [Portfolio home](../README.md) · [Vendor risk →](../03_Vendor_Risk_Assessment)
