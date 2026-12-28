"""What the evidence pack says about this module. Change it when the module changes (see evidence.py)."""

FACTS = {
    "name": "Lumen-17",
    "example": "output/2026-07",
    "skill": True,
    "purpose": ("Sorts a life insurer's general-ledger expenses into directly attributable and non-attributable costs "
     "(IFRS 17.B65-B66), allocates them to groups of contracts and reports variances."),
    "users": "Finance and actuarial staff who prepare the monthly close, and the controller who approves it.",
    "decision": ("A named controller decides on every unclear posting before the month is locked. Until then the cost stays "
     "in profit or loss."),
    "ai": [
        {
            "function": "Proposals for unclear postings, and a short commentary.",
            "on_when": "when its API key is set or `--mode llm` is chosen",
            "data_sent": ("posting ids, cost centre names, amounts, descriptions, vendor names and the totals of the month; "
             "descriptions and vendor names may hold personal data"),
            "safeguard": ("the model may not type a number. It names a figure by its key and code inserts it. A text that "
             "breaks this is refused and the rule-based proposal stays. Strict mode switches the function off."),
        },
    ],
    "data": ("The programs run on the machine they are started on and open no network connection, except for the "
     "optional AI function in section 2. They read files that the insurer supplies and record the fingerprint "
     "of the input files. The supplied GitHub workflows run on GitHub's servers, so real data must not be put "
     "there without an assessment. If an AI assistant runs the module, what it reads goes to its provider."),
    "limits": [
        "Life expenses only. The module does not measure the contractual service margin.",
        ("Allocation keys are inputs. The module checks that a key is signed off, current and complete, not "
         "whether the study behind it is right."),
        "The keyword rules and the thresholds are choices that the insurer has to approve.",
        "A person has to check that an AI text names the right figure and the right paragraph of the standard.",
        "Developed and tested on synthetic data only. It has not been used on a real insurer's close.",
    ],
}
