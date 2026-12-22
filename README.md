# Cloud & Endpoint SecOps Engineering Portfolio

Curated standalone artifacts demonstrating Azure IaC (AZ-104/SC-300), Sigma/osquery endpoint detections, OpenSearch SIEM retention, SBAR incident response, and automated pre-commit DLP scanning.

## Repository Map
- `detections/sigma/`: macOS persistence, `/tmp` execution, and perimeter SSH burst rules.
- `telemetry/osquery/`: Read-only macOS endpoint telemetry schedule.
- `siem/`: 14-day OpenSearch Index State Management retention policy.
- `iac/azure-az104-sc300-bicep/`: Zero-idle-cost Azure VNet, NSG, and RBAC lab template.
- `playbooks/sbar-ir-helpdesk/`: Structured SBAR incident & IT escalation runbook.
- `tools/dlp-precommit-scanner/`: Standalone Python DLP pre-commit checker with pytest & CI.
