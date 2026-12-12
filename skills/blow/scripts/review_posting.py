"""Reconcile one employer snapshot with a saved opportunity. No network or writes."""
import json
from pathlib import Path
import argparse


def decide(saved, employer):
    """The listing and the candidate's application have independent lifecycles."""
    identity = ("company", "reference", "location")
    if not all(isinstance(saved.get(k), str) and saved[k].strip()
               and saved[k] == employer.get(k) for k in identity):
        return "Check identity"
    if employer.get("filled") is True:
        return "Archive listing"
    if employer.get("filled") is not False or employer.get("form") != "accepting":
        return "Verify with employer"
    if saved.get("applied") is True:
        return "Already applied"
    if saved.get("applied") is not False:
        return "Check application history"
    return "Review for application"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshots", type=Path)
    args = parser.parse_args()
    for case in json.loads(args.snapshots.read_text(encoding="utf-8")):
        saved = case["saved"]
        print(saved["reference"], decide(saved, case["employer"]), sep=" · ")
