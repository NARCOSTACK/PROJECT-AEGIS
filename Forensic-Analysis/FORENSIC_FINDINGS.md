# PROJECT AEGIS — FORENSIC FINDINGS

## 1. Investigation Overview

**Project:** Project AEGIS — Enterprise Ransomware DFIR & Incident Response Lab  
**Organization:** ForgeCore Industries (Fictional)  
**Incident ID:** FCI-INC-001  
**Affected Endpoint:** FORGECORE-WIN11  
**Operating System:** Windows 11 24H2 Home  
**Incident Date:** 5 December 2026  
**Investigation Type:** Controlled Ransomware-Like Activity Reconstruction  
**Analysis Scope:** Endpoint telemetry, Windows event logs, execution artefacts, and file-system evidence.

## 2. Investigation Objective

The objective of this forensic examination was to reconstruct and analyse a controlled ransomware-like activity simulation conducted on a Windows endpoint.

The investigation focused on:

- Identifying the execution of the simulation process.
- Reconstructing the sequence of simulated file operations.
- Examining Windows security auditing and Sysmon telemetry.
- Reviewing Prefetch and Amcache artefacts.
- Examining available NTFS USN Journal records.
- Correlating independent evidence sources.
- Documenting findings, limitations, and confidence levels.

The exercise was conducted in an isolated virtual lab using fictional business documents and non-destructive simulation logic.

## 3. Evidence Sources Examined

The following evidence sources were collected or examined during the investigation:

| Evidence Source | Purpose |
|---|---|
| Sysmon Event ID 1 | Process creation and execution context |
| Windows Security Event ID 4663 | Audited object access activity |
| PowerShell Event ID 4104 | PowerShell script-block logging validation |
| Wazuh archives | Centralised endpoint telemetry validation |
| Prefetch artefact | Application execution-related metadata |
| Amcache hive | Application compatibility and execution-related metadata |
| NTFS USN Journal | File-system change journal examination |
| Simulation JSONL log | Recorded actions performed by the simulator |
| Consolidated forensic timeline | Correlation of available timestamps and events |

## 4. Simulation Activity Summary

The controlled simulation was executed using:

**Script:** `AEGIS_Experiment2_Simulator.py`  
**Incident ID:** FCI-INC-001  
**Execution Date:** 5 December 2026  
**Execution Time:** Approximately 19:28 IST

The simulator operated on fictional business documents using non-destructive operations.

The recorded activity consisted of:

| Activity | Count |
|---|---:|
| File reads | 5 |
| Harmless marker appends | 5 |
| Simulated file renames | 5 |
| Simulation note creation | 1 |
| **Total JSONL records** | **16** |

The simulation did not perform actual encryption, destructive deletion, persistence installation, lateral movement, or command-and-control communication.

Original fictional business documents were retained.

## 5. Process Execution Analysis

Sysmon Event ID 1 provided process creation telemetry associated with the simulation.

The examined process record identified:

- Image: `C:\Program Files\Python313\python.exe`
- Command line: `python AEGIS_Experiment2_Simulator.py`
- Parent process: `cmd.exe`
- Process ID: 2364 (hexadecimal `0x93c`)
- Integrity level: High
- Execution time: 5 December 2026, approximately 19:28:19 IST

The process information is consistent with the execution of the Python-based simulation.

The SHA-256 value recorded for the Python interpreter was:

`7C2FC2B303A4EE3CC14CC17B47BC6E8BCA98C78792EDD123B846A560DA44B203`

This hash identifies the examined Python interpreter file. It is not a malware hash and must not be interpreted as an indicator of compromise.

## 6. Windows Security Auditing Analysis

Windows Security Event ID 4663 was examined to validate audited object access activity.

The event records provide information about access to monitored objects, including the process responsible and the requested access rights.

A relevant event associated with the simulation note was identified:

- Object: `AEGIS_SIMULATION_NOTE.txt`
- Process ID: `0x93c`
- Record ID: 190856
- Access mask: `0x6`
- Approximate timestamp: 5 December 2026, 19:28:35 IST

The event was also located in the Wazuh raw archive.

Its process identifier and timestamp were consistent with the simulation execution context and the corresponding simulation log entry.

**Interpretation:** Event ID 4663 supports the occurrence of audited object access. By itself, it does not prove that file contents were modified or establish the complete sequence of file operations.

## 7. Sysmon and Wazuh Telemetry

The investigation validated the collection of relevant endpoint telemetry through Sysmon and Wazuh.

The following telemetry sources were verified during the lab:

- Sysmon process creation events.
- Windows Security object access events.
- PowerShell script-block logging.
- Wazuh File Integrity Monitoring alerts.
- Wazuh raw archive records.

The Wazuh archive contained the examined Security Event ID 4663 record.

PowerShell Event ID 4104 was also verified during telemetry validation. Its presence demonstrates script-block logging functionality but does not independently establish malicious PowerShell execution.

File Integrity Monitoring testing produced the following rule identifiers:

| Wazuh Rule ID | Recorded Activity |
|---|---|
| 554 | File added |
| 550 | File modified |
| 553 | File deleted |

These results validated the configured FIM functionality during testing. They should not be interpreted as proof that every simulated operation generated a corresponding alert.

## 8. Prefetch Analysis

The Prefetch artefact examined was:

`PYTHON.EXE-C69DC4EA.pf`

It was processed using PECmd version 2026.11.0.

The parsed artefact contained a last-run timestamp corresponding to approximately:

**5 December 2026, 19:28:19 IST**

This timestamp was consistent with the Sysmon process creation record for the Python interpreter.

The Prefetch artefact also contained execution-related metadata, including a historical run count and referenced files.

Important interpretation notes:

- The recorded run count of 12 represents historical application execution information, not 12 executions of the AEGIS simulator.
- Referenced files are not a complete execution transcript.
- Prefetch metadata supports application execution analysis but does not independently prove the simulator's complete activity.
- PECmd reported that it was not executed with administrative privileges; this limitation is relevant to the interpretation of its output.

## 9. Amcache Analysis

The Windows Amcache hive was processed using AmcacheParser version 2026.11.0.

The parser generated application-related metadata, including ProgramEntries and Unassociated output files.

Python-related metadata was observed in the unassociated entries.

However, the examined records did not establish a conclusive relationship between those entries and the exact Python interpreter execution involved in FCI-INC-001.

The available metadata included:

- An entry timestamp that did not correspond to the incident execution time.
- No confirmed full executable path in the examined entry.
- No independently established hash correlation with the incident interpreter.

**Interpretation:** The examined Amcache output provides application-related metadata but does not independently establish the execution of the AEGIS simulator during the incident.

The parser also reported that it was not executed with administrative privileges.

## 10. NTFS USN Journal Analysis

The NTFS USN Journal was exported and examined as part of the forensic investigation.

The collected export had the following SHA-256 value:

`4675e81d61dc787bf58abf1bbce63f192579bc2b7d3ef0ced9e8a8662ba01b71`

The examined export contained records beginning on 6 December 2026 at approximately 22:16:44 and continuing through 7 December 2026 at approximately 02:39:01.

These records were generated after the simulated incident on 5 December 2026.

Consequently:

- The examined export could not independently corroborate the incident-time file operations.
- The available records should not be used to claim that the simulated activity was absent.
- The export documents the state of the available journal data during the later collection period.

The USN Journal analysis is therefore treated as a limited supporting examination rather than direct confirmation of the incident activity.

## 11. Timeline Correlation

The consolidated forensic timeline combined timestamps from the available simulation and forensic evidence sources.

The principal correlation points were:

| Approximate Time (IST) | Evidence | Observation |
|---|---|---|
| 19:28:19 | Sysmon Event ID 1 | Python interpreter process creation |
| 19:28:19 | Prefetch | Python execution-related last-run timestamp |
| 19:28 onwards | Simulation JSONL | Recorded simulated file operations |
| 19:28:35 | Security Event ID 4663 | Audited access involving the simulation note |
| 19:28:35 | Simulation JSONL | Corresponding simulation note creation record |

The matching process context and closely aligned timestamps provide supporting correlation between the simulator execution and the examined endpoint telemetry.

The timeline represents a reconstruction from available artefacts. It is not a complete record of every operating-system operation.

## 12. Principal Findings

The investigation established the following findings:

1. A Python-based controlled simulation was executed on the Windows endpoint.
2. Sysmon Event ID 1 recorded process creation information consistent with the simulator execution.
3. Prefetch metadata contained a last-run timestamp consistent with the observed Python process execution.
4. The simulation JSONL log recorded 16 activity entries covering file reads, harmless marker appends, simulated renames, and note creation.
5. Windows Security Event ID 4663 provided evidence of audited object access associated with the simulation process.
6. The relevant 4663 record was also located in the Wazuh raw archive.
7. PowerShell logging and Wazuh FIM functionality were validated during lab testing.
8. The examined Amcache records did not conclusively establish the incident-time execution of the simulator.
9. The available USN Journal export was collected after the incident and could not independently corroborate the simulated file operations.

## 13. Evidence Confidence Assessment

| Finding | Assessment |
|---|---|
| Python simulator process execution | High |
| Recorded simulator activity sequence | High for the simulator's own log; not independent OS-level proof |
| Audited access to simulation note | High for the examined 4663 record |
| Wazuh archive receipt of examined 4663 event | High |
| Prefetch consistency with Python execution time | Supporting |
| Amcache correlation with incident execution | Inconclusive |
| USN Journal corroboration of incident-time activity | Not established |

Confidence assessments apply to the specific propositions stated above, not to the investigation as a whole.

## 14. Conclusion

The available evidence supports the reconstruction of a controlled ransomware-like simulation on the `FORGECORE-WIN11` endpoint.

Sysmon process creation telemetry, Prefetch metadata, the simulator's activity log, and Windows Security object access auditing provide mutually consistent evidence of the Python-based simulation and selected associated activity.

Wazuh successfully retained the examined Security Event ID 4663 record, demonstrating the collection and centralised availability of relevant endpoint telemetry.

Amcache and USN Journal findings were limited and were not treated as conclusive evidence of incident-time file operations.

The exercise demonstrates a practical endpoint DFIR workflow involving telemetry validation, controlled activity reconstruction, artefact examination, event correlation, and evidence-based reporting.

No actual ransomware encryption, destructive data loss, persistence, lateral movement, or command-and-control activity was established by this controlled exercise.

---

**Project:** Project AEGIS  
**Incident ID:** FCI-INC-001  
**Document:** Forensic Findings  
**Classification:** Academic Cybersecurity Research and DFIR Lab  
**Status:** Final Investigation Findings
