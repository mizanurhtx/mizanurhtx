"""Verify the public project destinations in the GitHub profile README."""
import json
import re
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
FEATURED = {
    "The-Missing-Alert", "SOC-Operations-Dashboard", "SIEM-Detection-Engineering",
    "Incident-Response-and-DFIR-Lab", "Enterprise-SOC-Automation-SOAR",
    "Cybersecurity-Engineering-Portfolio",
}


def targets():
    text = (BASE / "README.md").read_text(encoding="utf-8")
    return set(re.findall(r"\]\(https://github\.com/mizanurhtx/([\w.-]+)(?=[)#/])", text))


def main():
    links = targets()
    if links != FEATURED:
        raise SystemExit(f"Check profile links: {sorted(links ^ FEATURED)}")
    for repo in sorted(FEATURED):
        response = subprocess.check_output(
            ["gh", "api", f"repos/mizanurhtx/{repo}"], timeout=25
        )
        info = json.loads(response)
        if info["private"] or info["archived"] or info["full_name"] != "mizanurhtx/" + repo:
            raise SystemExit(f"Check visibility, name and status for {repo}")
        print("OK", repo)


if __name__ == "__main__":
    main()
