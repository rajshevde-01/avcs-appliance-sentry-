# AVCS: Appliance Vulnerability & Credential Sentry

## Overview
AVCS is a specialized security auditing tool for SOC teams to identify and remediate critical appliance vulnerabilities identified in the CISA KEV catalog. It focuses on hard-coded credentials and unauthorized file upload artifacts.

## Features
- **Credential Auditor**: Probes Zyxel devices for the `zyfwp` hard-coded administrative account (CVE-2020-29583).
- **Artifact Scanner**: Detects indicators of compromise (IoCs) related to Zoho ManageEngine file upload vulnerabilities (CVE-2019-8394, CVE-2020-10189).
- **Multi-Target Support**: Scans ranges or lists of appliances defined in YAML.
- **Containerized**: Ready for deployment via Docker.

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Configure targets in `config.yaml`.
3. Run the auditor: `python src/cli.py scan --config config.yaml`

## CLI Usage
```bash
# Standard Scan
python src/cli.py scan --config config.yaml

# JSON Export
python src/cli.py scan --config config.yaml --format json --output report.json
```