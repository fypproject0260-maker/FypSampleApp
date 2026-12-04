# fetch_sonarqube_findings.py
# Gets the security problems from SonarQube and saves them in the
# same format as sample_security_report.json, so the agent can read them.

import os
import json
import requests

# 1. Settings
SONAR_URL = os.getenv("SONAR_HOST_URL", "http://localhost:9000")
SONAR_TOKEN = os.getenv("SONAR_TOKEN")
PROJECT_KEY = os.getenv(
    "SONAR_PROJECT_KEY",
    "ditfyp-group_FypSampleApp_80d07e98-5791-4281-9439-eaaedb1cfb01"
)
OUTPUT_FILE = "sonarqube_report.json"

if not SONAR_TOKEN:
    print("Error: SONAR_TOKEN is not set.")
    raise SystemExit(1)

headers = {"Authorization": "Bearer " + SONAR_TOKEN}

# 2. Change SonarQube's severity words into the agent's words
severity_names = {
    "BLOCKER": "Critical",
    "HIGH": "High",
    "MEDIUM": "Medium",
    "LOW": "Low",
    "INFO": "Low",
}

def get_file_path(component):
    # SonarQube writes "projectkey:folder/file.js". Keep only the part after ":"
    return component.split(":", 1)[-1]

findings = []

# 3. Get the security issues (vulnerabilities)
response = requests.get(
    SONAR_URL + "/api/issues/search",
    headers=headers,
    params={
        "componentKeys": PROJECT_KEY,
        "impactSoftwareQualities": "SECURITY",
        "resolved": "false",
        "ps": 500,
    },
    timeout=30,
)
response.raise_for_status()

for issue in response.json()["issues"]:
    severity = "unknown"
    for impact in issue.get("impacts", []):
        if impact["softwareQuality"] == "SECURITY":
            severity = severity_names.get(impact["severity"], "unknown")

    findings.append({
        "type": "Security issue (" + issue["rule"] + ")",
        "description": issue["message"],
        "severity": severity,
        "file_path": get_file_path(issue["component"]),
        "line": issue.get("line", "unknown"),
    })

# 4. Get the security hotspots (places to double-check)
response = requests.get(
    SONAR_URL + "/api/hotspots/search",
    headers=headers,
    params={"project": PROJECT_KEY, "status": "TO_REVIEW", "ps": 500},
    timeout=30,
)
response.raise_for_status()

for hotspot in response.json()["hotspots"]:
    findings.append({
        "type": "Security hotspot (" + hotspot["ruleKey"] + ")",
        "description": hotspot["message"],
        "severity": severity_names.get(hotspot["vulnerabilityProbability"], "unknown"),
        "file_path": get_file_path(hotspot["component"]),
        "line": hotspot.get("line", "unknown"),
    })

# 5. Save everything in the agent's format
report = {"scanner": "SonarQube", "findings": findings}

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=2)

print("Found", len(findings), "security findings in SonarQube.")
print("Saved to", OUTPUT_FILE)