# PROJECT AEGIS — PROJECT OVERVIEW

## 1. Introduction

**Project AEGIS** is an enterprise-oriented Digital Forensics and Incident Response (DFIR) laboratory designed to demonstrate the detection, reconstruction, and forensic investigation of ransomware-like activity in a controlled virtual environment.

The project uses a fictional manufacturing organisation, ForgeCore Industries, to simulate an enterprise security incident involving a Windows endpoint.

The investigation combines endpoint security monitoring, controlled incident simulation, forensic artefact examination, event correlation, and incident reporting.

**Project Name:** Project AEGIS  
**Incident ID:** FCI-INC-001  
**Organisation:** ForgeCore Industries (Fictional)  
**Affected Endpoint:** FORGECORE-WIN11  
**Incident Date:** 5 December 2026  
**Project Domain:** Digital Forensics, Incident Response, Security Monitoring

---

## 2. Project Objectives

The primary objectives of Project AEGIS were to:

- Build an isolated multi-machine cybersecurity laboratory.
- Deploy and configure Wazuh for centralised security monitoring.
- Integrate Windows endpoint telemetry using Sysmon and Windows auditing.
- Validate PowerShell logging and File Integrity Monitoring.
- Conduct a controlled ransomware-like activity simulation.
- Investigate endpoint forensic artefacts.
- Correlate evidence from multiple sources to reconstruct incident activity.
- Produce a structured digital forensic investigation report.

---

## 3. Laboratory Architecture

The laboratory was developed using VMware with three virtual machines.

| Component | Platform | Purpose |
|---|---|---|
| Endpoint | Windows 11 24H2 Home | Incident simulation and telemetry generation |
| SIEM / Monitoring Server | Ubuntu Linux with Wazuh 4.14.9 | Centralised security monitoring |
| DFIR Workstation | Kali Linux | Forensic examination and investigation |

**Virtual Networking:** NAT and Host-only networking.

The environment was designed to provide an isolated and controlled investigation workflow without requiring Bridged networking.

---

## 4. Project Execution — Phases 1 to 5

### Phase 1 — Laboratory Foundation and Deployment

**Status: Completed**

The first phase established the foundational virtual cybersecurity laboratory.

Activities included:

- Deployment of Windows 11, Ubuntu, and Kali Linux virtual machines.
- Configuration of VMware virtual networking using NAT and Host-only adapters.
- Installation and initial configuration of Wazuh.
- Deployment of the Wazuh agent on the Windows endpoint.
- Establishment of endpoint-to-manager communication.
- Initial verification of the monitoring environment.

**Outcome:** A functioning multi-machine virtual DFIR laboratory was established.

### Phase 2 — Incident Preparation and Telemetry Verification

**Status: Completed**

The second phase focused on preparing the Windows endpoint for incident monitoring and validating the collection of security telemetry.

Activities included:

- Installation and configuration of Microsoft Sysmon.
- Configuration of Windows Security Object Access auditing.
- Validation of Security Event ID 4663.
- Verification of PowerShell Script Block Logging through Event ID 4104.
- Integration and verification of Sysmon telemetry in Wazuh.
- Configuration and testing of Wazuh File Integrity Monitoring.
- Validation of FIM rule activity, including rules 554, 550, and 553.
- Verification of relevant endpoint records in Wazuh archives.

**Outcome:** The required endpoint monitoring and telemetry collection mechanisms were configured and tested.

### Phase 3 — Controlled Incident Simulation

**Status: Completed**

A controlled ransomware-like activity simulation was conducted on the Windows endpoint under incident identifier `FCI-INC-001`.

A Python-based simulator performed non-destructive operations against five fictional business documents representing Finance, HR, Legal, Management, and Operations.

The recorded simulation activity consisted of:

| Simulated Operation | Count |
|---|---:|
| File reads | 5 |
| Harmless marker appends | 5 |
| Simulated file renames | 5 |
| Simulation note creation | 1 |
| **Total recorded entries** | **16** |

The simulator generated a JSONL activity log documenting the operations.

No actual encryption, destructive deletion, persistence, lateral movement, or command-and-control communication was implemented.

**Outcome:** A reproducible, controlled ransomware-like activity scenario was executed and documented.

### Phase 4 — Incident Detection and Response Analysis

**Status: Completed**

The fourth phase focused on examining the endpoint telemetry generated during the controlled simulation.

Activities included:

- Examination of Sysmon process creation telemetry.
- Identification of the Python simulator execution context.
- Examination of Windows Security Event ID 4663.
- Validation of relevant event records in Wazuh raw archives.
- Examination of PowerShell logging evidence.
- Review of File Integrity Monitoring activity.
- Correlation of process identifiers and timestamps with simulation records.
- Reconstruction of selected incident activity.

A relevant Security Event ID 4663 record associated with the simulation note was identified and correlated with the simulation log and process context.

**Outcome:** Selected endpoint telemetry was correlated to reconstruct the controlled incident activity.

### Phase 5 — Digital Forensic Investigation

**Status: Completed**

The fifth phase involved examining selected Windows forensic artefacts to support the reconstruction of the simulated incident.

The investigation included:

**1. Windows Event Log Examination**
- Security Event ID 4663.
- Sysmon Event ID 1 process creation records.
- Relevant PowerShell logging records.

**2. Prefetch Analysis**
- Examination of `PYTHON.EXE-C69DC4EA.pf`.
- Processing using PECmd version 2026.11.0.
- Analysis of execution-related metadata and timestamps.

**3. Amcache Analysis**
- Examination of the Windows Amcache hive.
- Processing using AmcacheParser version 2026.11.0.
- Review of application-related metadata.

**4. NTFS USN Journal Examination**
- Export and examination of NTFS USN Journal records.
- Documentation of the collection period and its limitations.

**5. Timeline Reconstruction**
- Consolidation of relevant timestamps from the available evidence sources.
- Correlation of process execution, Prefetch metadata, simulation activity, and Windows auditing records.
- Preparation of a consolidated forensic timeline.

**Outcome:** Selected endpoint artefacts were examined, correlated, and documented, with evidentiary limitations explicitly recorded.

---

## 5. Technologies and Tools

| Technology / Tool | Application |
|---|---|
| VMware | Virtual laboratory infrastructure |
| Windows 11 | Incident simulation endpoint |
| Ubuntu Linux | Wazuh monitoring server |
| Kali Linux | DFIR workstation |
| Wazuh 4.14.9 | Security monitoring and FIM |
| Microsoft Sysmon | Endpoint process telemetry |
| Windows Event Viewer | Windows event examination |
| PECmd | Prefetch artefact analysis |
| AmcacheParser | Amcache examination |
| Python | Controlled incident simulation |
| PowerShell | Endpoint administration and telemetry validation |

---

## 6. Forensic Evidence Sources

The investigation used the following evidence sources:

- Windows Security Event Logs.
- Sysmon Operational Event Logs.
- PowerShell Operational Event Logs.
- Wazuh raw archive records.
- Windows Prefetch artefacts.
- Windows Amcache metadata.
- NTFS USN Journal export.
- Simulator JSONL activity log.
- Consolidated forensic timeline.

Each evidence source was evaluated according to its relevance, reliability, and limitations.

---

## 7. Investigation Findings

The investigation established that:

1. The Python-based simulator was executed on the Windows endpoint.
2. Sysmon recorded process creation information consistent with the simulator execution.
3. Prefetch metadata contained a last-run timestamp consistent with the observed Python execution.
4. The simulation log recorded 16 entries representing the controlled file operations.
5. Security Event ID 4663 provided evidence of audited object access associated with the simulation process.
6. The relevant 4663 event was also available in the Wazuh raw archive.
7. PowerShell logging and Wazuh FIM functionality were validated during testing.
8. The examined Amcache entries did not conclusively establish incident-time execution.
9. The available USN Journal export was collected after the incident and could not independently corroborate the simulated file operations.

The investigation did not establish actual ransomware encryption, destructive data loss, persistence, lateral movement, or command-and-control activity.

---

## 8. Final Project Deliverables

The project includes the following documentation and artefacts:

| Directory | Contents |
|---|---|
| `Lab-Architecture/` | Sanitised laboratory architecture documentation and diagram |
| `Simulation/` | Simulator, simulation methodology, and sanitised sample activity log |
| `Forensic-Analysis/` | Forensic findings, limitations, and selected analysis outputs |
| `DFIR-Report/` | Final digital forensic investigation report |
| `Screenshots/` | Selected screenshots documenting the project workflow |
| `Documentation/` | Project overview and evidence register |

---

## 9. Safety and Ethical Considerations

Project AEGIS was conducted as a defensive cybersecurity and academic DFIR laboratory exercise.

The simulation used fictional business documents and non-destructive operations.

It did not implement:

- Functional ransomware encryption.
- Destructive file wiping.
- Credential theft.
- Persistence mechanisms.
- Lateral movement.
- Malware propagation.
- Command-and-control infrastructure.

The project was designed to demonstrate forensic investigation and security monitoring concepts without conducting harmful activity.

---

## 10. Investigation Limitations

The project relied on selected endpoint telemetry and forensic artefacts.

A full disk image, live memory acquisition, and network packet capture were not performed.

Certain artefacts provided supporting or inconclusive evidence rather than direct confirmation of incident activity.

The detailed technical and evidentiary limitations are documented in:

`Forensic-Analysis/LIMITATIONS.md`

---

## 11. Conclusion

Project AEGIS demonstrates an end-to-end practical DFIR workflow, beginning with the construction of a virtual laboratory and ending with the forensic examination and documentation of a controlled ransomware-like incident.

Across five completed technical phases, the project established endpoint monitoring, validated security telemetry, executed a controlled simulation, analysed incident activity, examined Windows forensic artefacts, and reconstructed a timeline from available evidence.

The project demonstrates how SIEM telemetry, endpoint auditing, execution artefacts, and forensic analysis can be combined to support an evidence-based incident investigation.

**Project:** Project AEGIS  
**Incident ID:** FCI-INC-001  
**Organisation:** ForgeCore Industries (Fictional)  
**Classification:** Academic Cybersecurity and DFIR Laboratory  
**Technical Phases:** 1–5 Completed  
