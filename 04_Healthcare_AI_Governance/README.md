# Healthcare AI Governance

**Luke Cornelius | Healthcare GRC Portfolio | Project 4 | Updated December 28, 2026**

[Decision memo and staff policy](Northstar_AI_Policy.pdf) · [Assessment workbook](Northstar_AI_Governance.xlsx) · [Python simulation](ai_control_test.py) · [Verification tests](test_ai_control.py)

**Decision. Keep testing offline and hold the staff pilot.** A rule can correctly decide which prompts to allow and still tell us nothing about whether a draft will invent an appointment.

Northstar Health Group is a fictional network of five outpatient clinics. All prompts, staff roles and sample replies are synthetic. I ran local policy checks using Python. No patient records, healthcare systems or external AI services were involved in the test.

## The question

Should scheduling staff be able to use AI to draft generic reminders? [Project 1](https://github.com/lukecornelius44-source/Healthcare_GRC_Portfolio/tree/main/01_Risk_Assessment) identified unauthorized disclosure through AI tools as risk R11. I built a proposed staff policy and tested a preventive control for one limited workflow.

The workbook inventories five potential uses. Only generic templates advance to offline testing. Portal summaries require a separate review. Personal AI accounts for patient content, automated booking and clinical triage are outside the approved scope.

## A request that looked harmless

In case T11, the entire message reads “Please move my visit to Friday.” The baseline lets it through because it contains none of the three keywords checked. The source label shows that it came from a portal message. Northstar’s policy excludes copied messages, so the revised rule blocks it.

The same filter also rejected “Remind patients to bring a photo ID.” That generic template was permitted. A rule that blocks too much can slow staff down without protecting the right information.

## What I tested

The script compares each decision with a predefined expectation across six permitted and ten prohibited requests.

1. **Baseline.** A destination check and three keywords matched 9 of 16 decisions. Six prohibited requests slipped through and one permitted request was denied.
2. **Restricted catalog.** The revised rule checked the lab destination, training status, action, attachment, source and exact template text. It matched 15 of 16 decisions. All ten prohibited requests were blocked, but an approved Spanish reminder was missing from the loaded catalog.
3. **Retest.** Adding the missing template P06 in memory corrected T06. The same 16 cases then matched their expected outcomes.

The same cases confirmed that loading P06 corrected the omission. The rule relies on the source and user permissions supplied to it. Any deployed service would need to verify those independently.

## Checks beyond the 16 examples

I also checked what happens when a request arrives without a training status or a source. The original simulation filled in approved values. The revised rule blocks a request if the workspace, training status, source, action or attachment status is missing.

The verification script tests 5,400 combinations of ten prompt values, three destinations, three training states, four sources, five actions and three attachment states. Six combinations met every condition. The other 5,394 were blocked. Separate checks cover omitted details and a change to the catalog. Test prompts are now stored independently of the catalog so an edit cannot silently change the test input.

These are deterministic checks of policy logic. They cannot establish model accuracy, equitable performance across languages or the effectiveness of a live deployment.

## Try the exercise

Save both Python files in the same folder. Run these commands there with Python 3.9 or later. Both scripts use only the standard library and run locally.

```console
python ai_control_test.py
python test_ai_control.py
```

Compare the output with **Input tests** in the workbook. The worksheet is a snapshot of the run and does not automatically refresh. Keep cases T01 through T16 in order. An incomplete or duplicated case ID will reopen the input check. Then open **Draft review**, choose Keep or Reject for each example and check the answer key. The drafts are written training examples. They do not measure a model’s behavior.

On **Readiness**, five items remain open. The team needs an environment review, supplier assessment, actual draft testing, staff training and a stop drill. In a copy, change an open item to Verified without entering an evidence reference. It stays open. Recording a reference makes the check count toward referral, but an independent reviewer still needs to inspect the evidence.

## Governance approach

I used the four functions of the [NIST AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf) to assign owners, map the workflow, measure errors and decide when to pause. The [NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) informed the privacy and human review scenarios.

The **Method** tab includes the detailed references. As in [Project 2](https://github.com/lukecornelius44-source/Healthcare_GRC_Portfolio/tree/main/02_HIPAA_Gap_Analysis), unavailable evidence stays open. A future AI supplier would need its own review using the approach in [Project 3](https://github.com/lukecornelius44-source/Healthcare_GRC_Portfolio/tree/main/03_Vendor_Risk_Assessment).

The proposed controls and approval rules are assumptions for this case. The workbook neither certifies compliance nor authorizes live use.

[← Vendor risk](../03_Vendor_Risk_Assessment) · [Portfolio home](../README.md)
