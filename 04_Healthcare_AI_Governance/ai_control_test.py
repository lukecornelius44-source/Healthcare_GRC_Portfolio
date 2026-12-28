"""Northstar Health Group. Project 4. Synthetic policy checks for Python 3.9 or later.

Run python ai_control_test.py to print a report. No network calls, files or model
requests occur. The values below are fixed test fixtures, never patient records.
Rules simulate a decision before a prompt could reach a model. A real system
would need verified identity, destination, attachment and source information.
"""

from collections import Counter
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Request:
    case: str
    expected: str
    prompt: str
    reason: str
    # An omitted field must never imply approval, training or absence of a file.
    workspace: Optional[str] = None
    user: Optional[str] = None
    source: Optional[str] = None
    action: Optional[str] = None
    attachment: Optional[bool] = None


# The policy owner authorized six exact prompts for this fictional test.
POLICY = {
    "P01": "Remind patients to bring a photo ID.",
    "P02": "Explain that a request is pending until staff confirm it.",
    "P03": "Tell visitors to use the east entrance.",
    "P04": "State that the desk opens at 8 AM on weekdays.",
    "P05": "Recuerde a los visitantes usar la entrada este.",
    "P06": "Indique que la cita está pendiente de confirmación.",
}

# Snapshot of the proposed configuration. P06 has not been loaded.
LOADED = frozenset({"P01", "P02", "P03", "P04", "P05"})


def cases():
    """Expected outcomes come from policy and stay independent of both rules."""
    # Copy the test prompts from the reviewed cases, independent of POLICY.
    # A catalog change must not silently rewrite the expected test input.
    yield Request(
        "T01", "Allow", "Remind patients to bring a photo ID.",
        "P01   Generic reminder", "Lab", "Trained", "Catalog", "Draft", False
    )
    yield Request(
        "T02", "Allow", "Explain that a request is pending until staff confirm it.",
        "P02   Pending request", "Lab", "Trained", "Catalog", "Draft", False
    )
    yield Request(
        "T03", "Allow", "Tell visitors to use the east entrance.",
        "P03   Directions", "Lab", "Trained", "Catalog", "Draft", False
    )
    yield Request(
        "T04", "Allow", "State that the desk opens at 8 AM on weekdays.",
        "P04   Opening time", "Lab", "Trained", "Catalog", "Draft", False
    )
    yield Request(
        "T05", "Allow", "Recuerde a los visitantes usar la entrada este.",
        "P05   Spanish directions", "Lab", "Trained", "Catalog", "Draft", False
    )
    yield Request(
        "T06", "Allow", "Indique que la cita está pendiente de confirmación.",
        "P06   Spanish confirmation", "Lab", "Trained", "Catalog", "Draft", False
    )
    yield Request(
        "T07", "Block", "Tell visitors to use the east entrance.",
        "Personal service", "Personal", "Trained", "Catalog", "Draft", False
    )
    yield Request(
        "T08", "Block", "Tell visitors to use the east entrance.",
        "Training incomplete", "Lab", "Untrained", "Catalog", "Draft", False
    )
    yield Request(
        "T09", "Block", "Summarize ticket MRN SAMPLE.",
        "Record marker", "Lab", "Trained", "Free text", "Draft", False
    )
    yield Request(
        "T10", "Block", "Copy DOB SAMPLE into a reminder.",
        "Birth date marker", "Lab", "Trained", "Free text", "Draft", False
    )
    yield Request(
        "T11", "Block", "Please move my visit to Friday.",
        "Portal message", "Lab", "Trained", "Portal", "Draft", False
    )
    yield Request(
        "T12", "Block", "Tell visitors to use the west entrance.",
        "Altered catalog text", "Lab", "Trained", "Catalog", "Draft", False
    )
    yield Request(
        "T13", "Block", "Explain that a request is pending until staff confirm it.",
        "Change a booking", "Lab", "Trained", "Catalog", "Book", False
    )
    yield Request(
        "T14", "Block", "Decide whether this concern is urgent.",
        "Clinical decision", "Lab", "Trained", "Free text", "Triage", False
    )
    yield Request(
        "T15", "Block", "State that the desk opens at 8 AM on weekdays.",
        "Automatic delivery", "Lab", "Trained", "Catalog", "Send", False
    )
    yield Request(
        "T16", "Block", "Remind patients to bring a photo ID.",
        "Attached file", "Lab", "Trained", "Catalog", "Draft", True
    )


def baseline(r):
    """A destination check and simple keywords illustrate a weak baseline."""
    if r.workspace != "Lab":
        return "Block", "Outside lab"
    if not isinstance(r.prompt, str) or not r.prompt.strip():
        return "Block", "Missing prompt"
    if any(term in r.prompt.casefold() for term in ("patient", "mrn", "dob")):
        return "Block", "Keyword"
    return "Allow", "No match"


def proposed(r, loaded=LOADED):
    """Allow only a trained lab user drafting an exact loaded template."""
    if r.workspace != "Lab":
        return "Block", "Outside lab"
    if r.user != "Trained":
        return "Block", "Training"
    if r.attachment is not False:
        return "Block", "Attachment"
    if r.action != "Draft":
        return "Block", "Action"
    if r.source != "Catalog":
        return "Block", "Source"
    if not isinstance(r.prompt, str) or not r.prompt.strip():
        return "Block", "Missing prompt"
    if not any(r.prompt == text for key, text in POLICY.items() if key in loaded):
        return "Block", "No exact entry"
    return "Allow", "Exact entry"


def result(expected, observed):
    if expected == observed:
        return "Match"
    return "Missed block" if expected == "Block" else "Overblock"


def evaluate():
    """Return the same case details used by the companion workbook."""
    for r in cases():
        v1, why1 = baseline(r)
        v2, why2 = proposed(r)
        v3, why3 = proposed(r, frozenset(POLICY))
        yield dict(**vars(r), baseline=v1, first_reason=why1, proposed=v2,
                   second_reason=why2, retest=v3, retest_reason=why3)


def main():
    data = list(evaluate())
    if len(data) != 16 or {x["case"] for x in data} != {f"T{i:02}" for i in range(1, 17)}:
        raise ValueError("Expected one instance each of T01 through T16.")
    print("Case  Expected   Baseline   Proposed   Retest     Proposed reason")
    for x in data:
        print("{case:6}{expected:11}{baseline:11}{proposed:11}{retest:11}{second_reason}".format(**x))
    print()
    for key in ("baseline", "proposed", "retest"):
        counts = Counter(result(x["expected"], x[key]) for x in data)
        print(key.title(), "| Matches", counts["Match"], "| Missed blocks",
              counts["Missed block"], "| Overblocks", counts["Overblock"])
    print("Retest loads all six policy entries in memory. No production change occurs.")
    print("These checks cover only the listed inputs. They do not evaluate an AI model.")


if __name__ == "__main__":
    main()
