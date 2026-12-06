
# Placement ZTCG Internship - Security Lab

## Project Overview

This repository is developed for the
Placement.pk Cloud Security & DevSecOps
Internship Cohort 2027.

It demonstrates repository security,
secret scanning, security governance,
and synthetic SIEM telemetry generation.

## Project Objectives

- Prevent accidental secret exposure.
- Configure Gitleaks secret scanning.
- Establish vulnerability disclosure guidelines.
- Generate synthetic authentication events.
- Generate synthetic API security events.
- Document reproducible security checks.

## Technology Stack

- Ubuntu Linux
- VMware Workstation
- Git and GitHub
- Python 3
- Gitleaks
- Pre-Commit
- GitHub Actions
- Visual Studio Code

## Repository Structure

```text
placement-ztcg-internship/
├── .github/
│   └── workflows/
│       └── security-scan.yml
├── scripts/
│   └── generate_logs.py
├── logs/
│   └── synthetic_security_logs.jsonl
├── .gitignore
├── .gitleaks.toml
├── .pre-commit-config.yaml
├── SECURITY.md
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd placement-ztcg-internship
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install Pre-Commit:

```bash
pip install pre-commit
pre-commit install
```

## Generate Synthetic Security Logs

Generate 100 events:

```bash
python3 scripts/generate_logs.py
```

Generate 200 events:

```bash
python3 scripts/generate_logs.py --count 200
```

Generate reproducible events:

```bash
python3 scripts/generate_logs.py --count 100 --seed 2027
```

## Inspect Logs

```bash
head -n 5 logs/synthetic_security_logs.jsonl
```

## Secret Scanning

Run Gitleaks:

```bash
gitleaks git .
```

Run Pre-Commit:

```bash
pre-commit run --all-files
```

Run staged-change scanning:

```bash
gitleaks protect --staged
```

## Synthetic Event Categories

- Successful authentication
- Failed authentication
- IDOR access probes
- Normal API requests

All logs are synthetic and use example IP addresses.
No real credentials or customer information are used.

## Security Governance

See [SECURITY.md](SECURITY.md) for:

- Project scope
- Vulnerability reporting
- Response SLA
- Coordinated disclosure
- Responsible use

## Security Automation

GitHub Actions runs Gitleaks during pushes
to the main branch and Pull Requests targeting main.

## Branch Protection

Recommended main branch protections:

- Require Pull Requests.
- Require successful security checks.
- Prevent force pushes.
- Prevent branch deletion.

## Disclaimer

This project is intended for educational
and defensive security learning only.

All testing must take place in authorized
and controlled environments.
