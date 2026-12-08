# PROJECT AEGIS — SCREENSHOT INDEX

## 1. Purpose
This directory contains selected visual evidence documenting the configuration, execution, monitoring, and forensic investigation activities performed during Project AEGIS. Screenshots are provided to support the technical documentation and demonstrate key stages of the controlled DFIR laboratory exercise.

All screenshots published in this repository must be reviewed and sanitised before upload.

---

## 2. Included Screenshot Collection

| No. | Category | Filename | Description | Status |
| :--- | :--- | :--- | :--- | :--- |
| **01a** | Laboratory Architecture | `01a-Lab-Architecture-Ubuntu-Wazuh-IP.png` | Ubuntu Wazuh manager network/IP configuration | Included |
| **01b** | Laboratory Architecture | `01b-Lab-Architecture-Kali-DFIR-IP.png` | Kali DFIR workstation network/IP configuration | Included |
| **01c** | Laboratory Architecture | `01c-Lab-Architecture-Windows-Endpoint-IP.png` | Windows endpoint network/IP configuration | Included |
| **02** | Wazuh Dashboard | `02-Wazuh-Dashboard.png` | Centralised security monitoring interface | Included |
| **03** | Wazuh Agent Status | `03-Wazuh-Agent-Status.png` | Windows endpoint agent connected to the manager (Dashboard) | Included |
| **03b** | Wazuh Agent Status | `03b-Wazuh-Agent-Status-CLI.png` | Windows endpoint agent active status verification (CLI) | Included |
| **04** | Sysmon Configuration | `04-Sysmon-Configuration.png` | Endpoint telemetry configuration (`ossec.conf` Sysmon integration) | Included |
| **04b** | Sysmon Configuration | `04b-Sysmon-Version.png` | Sysmon version and deployment verification | Included |
| **05** | Security Event 4663 | `05-Security-Event-4663.png` | Windows object access auditing evidence | Included |
| **06** | PowerShell Event 4104 | `06-PowerShell-Event-4104.png` | PowerShell script-block logging event received in Wazuh | Included |
| **06b** | PowerShell Event 4104 | `06b-PowerShell-ScriptBlock-Logging-Enabled.png` | PowerShell script-block logging policy configuration | Included |
| **07a** | Wazuh FIM Alerts | `07a-Wazuh-FIM-Alerts-Creation.png` | File Integrity Monitoring alert — file creation | Included |
| **07b** | Wazuh FIM Alerts | `07b-Wazuh-FIM-Alerts-Modification.png` | File Integrity Monitoring alert — file modification | Included |
| **07c** | Wazuh FIM Alerts | `07c-Wazuh-FIM-Alerts-Deletion.png` | File Integrity Monitoring alert — file deletion | Included |
| **08** | Simulation Execution | `08-Simulation-Execution.png` | Controlled Python ransomware simulation execution | Included |
| **08b** | Simulation Execution | `08b-Simulation-Execution-Completed.png` | Simulation completion output | Included |
| **09** | Simulation Activity Log | `09-Simulation-Activity-Log.png` | Sample simulation activity log | Included |
| **10** | Sysmon Process Creation | `10-Sysmon-Process-Creation.png` | Python simulator process creation record (Sysmon Event ID 1) | Included |
| **11** | Prefetch Analysis | `11-Prefetch-Analysis.png` | PECmd Prefetch analysis output | Included |
| **11b** | Prefetch Analysis | `11b-Prefetch-Referenced-Files.png` | Prefetch referenced AEGIS files | Included |
| **12** | Amcache Analysis | `12-Amcache-Analysis.png` | AmcacheParser Python execution entry | Included |
| **12b** | Amcache Analysis | `12b-Amcache-Header.png` | Amcache hive header verification | Included |
| **13** | USN Journal Examination | `13-USN-Journal-Examination.png` | NTFS USN Journal examination | *Pending* |
| **14** | Consolidated Timeline | `14-Consolidated-Timeline.png` | Correlated JSONL forensic event timeline | Included |
| **15** | Final DFIR Report | `15-Final-DFIR-Report.png` | Final investigation report cover or representative page | *Pending* |

---

## 3. Directory Structure (`Project_AEGIS_Screenshots/`)

```text
Project_AEGIS_Screenshots/
├── 01a-Lab-Architecture-Ubuntu-Wazuh-IP.png
├── 01b-Lab-Architecture-Kali-DFIR-IP.png
├── 01c-Lab-Architecture-Windows-Endpoint-IP.png
├── 02-Wazuh-Dashboard.png
├── 03-Wazuh-Agent-Status.png
├── 03b-Wazuh-Agent-Status-CLI.png
├── 04-Sysmon-Configuration.png
├── 04b-Sysmon-Version.png
├── 05-Security-Event-4663.png
├── 06-PowerShell-Event-4104.png
├── 06b-PowerShell-ScriptBlock-Logging-Enabled.png
├── 07a-Wazuh-FIM-Alerts-Creation.png
├── 07b-Wazuh-FIM-Alerts-Modification.png
├── 07c-Wazuh-FIM-Alerts-Deletion.png
├── 08-Simulation-Execution.png
├── 08b-Simulation-Execution-Completed.png
├── 09-Simulation-Activity-Log.png
├── 10-Sysmon-Process-Creation.png
├── 11-Prefetch-Analysis.png
├── 11b-Prefetch-Referenced-Files.png
├── 12-Amcache-Analysis.png
├── 12b-Amcache-Header.png
└── 14-Consolidated-Timeline.png
```

---

## 4. Screenshot Sanitisation Requirements
Before publishing any screenshot, verify that it does not expose:
* Passwords or authentication tokens.
* Wazuh agent keys or API credentials.
* Personal usernames or email addresses.
* Unnecessary private IP addresses or network identifiers.
* Personal file paths or unrelated desktop information.
* Sensitive browser tabs or notifications.
* Unrelated personal information.

Do not alter forensic evidence to make it appear different. If a screenshot requires redaction, retain the original privately and publish a clearly sanitised copy.

---

## 5. Evidence Integrity
Screenshots are supplementary documentation and should not replace original forensic artefacts, event records, or exported analysis files. Where applicable, correlate screenshots with the corresponding evidence filenames and investigation findings.

---

## 6. Publication Status
Only screenshots that have been reviewed for accuracy, relevance, and sensitive information should be included in the public repository. Items **13** (`13-USN-Journal-Examination.png`) and **15** (`15-Final-DFIR-Report.png`) remain pending addition to the archive.

* **Project:** Project AEGIS
* **Incident ID:** FCI-INC-001
* **Directory:** `Project_AEGIS_Screenshots`
* **Total Included Files:** 23
* **Classification:** Academic Cybersecurity and DFIR Laboratory
