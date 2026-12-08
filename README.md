# PROJECT AEGIS
## Enterprise Ransomware DFIR & Incident Response Lab

Project AEGIS is a defensive digital forensics and incident response (DFIR) lab that reconstructs and investigates controlled ransomware-like file activity in a Windows endpoint environment.

The project demonstrates how endpoint telemetry, centralized SIEM collection, Windows forensic artefacts, and evidence correlation can support an incident investigation.

> **Scope and safety:** This is a controlled academic lab. The simulation used harmless file operations and simulated file extensions; it did not perform real encryption, destructive deletion, persistence, lateral movement, command-and-control activity, or propagation.

## Project objectives

- Build a segmented virtual DFIR lab using Windows, Ubuntu/Wazuh, and Kali Linux.
- Collect and validate Windows endpoint telemetry.
- Simulate a bounded ransomware-like activity scenario using disposable working copies.
- Examine selected Windows forensic artefacts.
- Correlate process execution, file-access telemetry, and simulation records into an investigation timeline.
- Document findings, evidence handling, limitations, and defensive recommendations.

## Lab environment

| Component | Role |
|---|---|
| Windows 11 endpoint (`FORGECORE-WIN11`) | Incident simulation target and evidence source |
| Ubuntu Server with Wazuh | SIEM manager and endpoint telemetry collection |
| Kali Linux | DFIR analysis workstation |
| VMware networking | Isolated NAT and host-only lab networking |

The environment details above describe the project lab. Addresses, credentials, host-specific configuration, and other sensitive operational details are intentionally not published.

## Investigation scenario

- **Organization:** ForgeCore Industries (fictional)
- **Incident ID:** `FCI-INC-001`
- **Affected endpoint:** `FORGECORE-WIN11`
- **Incident date:** 5 December 2026
- **Scenario:** Controlled ransomware-like file activity using disposable working copies

The simulation generated file-access and file-operation records, applied a simulated `.locked-simulated` extension to working copies, and created a simulation note. Original business-data files were retained.

## Telemetry and forensic sources

The investigation used or examined selected sources including:

- Windows Security auditing, including Event ID 4663
- Sysmon process-creation telemetry, including Event ID 1
- PowerShell Script Block Logging, including Event ID 4104
- Wazuh endpoint collection and raw event archives
- Windows Prefetch
- Amcache
- NTFS USN Change Journal
- SHA-256 hashes for selected evidence files
- Simulator JSONL activity records

Not every source provided equally strong incident-specific evidence. See the limitations and findings documentation before drawing conclusions.

## Repository structure

```text
PROJECT-AEGIS/
├── README.md
├── .gitignore
├── DFIR-Report/
│   └── (sanitized final report PDF and DOCX, added separately)
├── Lab-Architecture/
│   └── LAB_ARCHITECTURE.md
├── Simulation/
│   └── SIMULATION_METHODOLOGY.md
├── Forensic-Analysis/
│   ├── FORENSIC_FINDINGS.md
│   └── LIMITATIONS.md
├── Screenshots/
│   └── SCREENSHOT_INDEX.md
└── Documentation/
    ├── PROJECT_OVERVIEW.md
    └── EVIDENCE_REGISTER_TEMPLATE.csv
```

## Key investigation observations

- Sysmon process-creation telemetry recorded execution of the Python interpreter associated with the controlled simulation.
- Security Event ID 4663 provided evidence of audited object access; by itself, this event does not prove that file contents were modified.
- The simulation JSONL records documented the controlled file operations.
- Prefetch timing was consistent with the observed process-execution timeline, but Prefetch is not a transcript of program activity.
- Amcache contained Python-related metadata, but the available record was not conclusively attributable to the incident interpreter.
- The exported USN Journal data was collected after the incident window and could not independently corroborate the simulated activity.

These observations are scoped to this lab and should not be generalized into claims of universal ransomware detection effectiveness.

## Reproducibility and responsible use

This repository is intended for education, defensive security learning, and portfolio review. Reproduction should take place only in an isolated, authorized lab using disposable test data.

Do not run unknown scripts on production systems. Review scripts before execution and preserve original evidence when conducting forensic work.

## Limitations

This was a single-endpoint controlled reconstruction, not a live ransomware incident or a statistically powered detection study. No full disk image, memory acquisition, or packet capture was obtained. No confirmed malicious infrastructure, real ransomware payload, or destructive data loss was established.

Further detail is provided in [`Forensic-Analysis/LIMITATIONS.md`](Forensic-Analysis/LIMITATIONS.md).

## Project status

The controlled lab, incident simulation, investigation, and final DFIR report have been completed. This public repository is being prepared as a sanitized portfolio release. Any omitted raw evidence or sensitive configuration is intentionally excluded.

## Author

**Mumukshu**  
GitHub: [@narcostack](https://github.com/narcostack)
