# PROJECT AEGIS — INVESTIGATION LIMITATIONS

## 1. Purpose

This document records the technical, operational, and evidentiary limitations encountered during Project AEGIS.

The purpose is to distinguish confirmed observations from assumptions, identify gaps in the available evidence, and ensure that conclusions remain proportionate to the evidence examined.

Project AEGIS was a controlled ransomware-like activity reconstruction conducted in an isolated virtual laboratory. It was not an investigation of a live ransomware infection.

## 2. Controlled Simulation Limitations

The incident was simulated using a Python-based program and fictional business documents.

The simulation performed:

- Five file-read operations.
- Five harmless marker appends.
- Five simulated file renames.
- One simulation note creation.

The simulation did not implement actual ransomware encryption, destructive deletion, persistence, lateral movement, command-and-control communication, or propagation.

Therefore, the observed activity must not be represented as evidence of a real ransomware infection.

The simulation JSONL log records actions performed by the simulator. It is not an independent operating-system audit source and cannot, by itself, prove that every recorded operation generated a corresponding Windows event.

## 3. Endpoint Acquisition Limitations

The investigation relied on selected endpoint artefacts and telemetry.

The following acquisition methods were not performed:

- Full physical or logical disk imaging.
- Live memory acquisition.
- Complete volatile system-state collection.
- Network packet capture.
- Comprehensive acquisition of all Windows event logs.
- Full forensic preservation of every endpoint artefact before analysis.

Consequently, the investigation cannot provide a complete forensic representation of the endpoint at the time of simulation.

## 4. Windows Event Log Limitations

Windows Security Event ID 4663 was examined to identify audited object access.

However, Event ID 4663:

- Records access to an audited object.
- Does not independently establish that file contents were modified.
- Does not provide a complete record of every file-system operation.
- Depends on the configured audit policy and applicable auditing permissions.

Sysmon Event ID 1 provided process creation information but does not independently prove every subsequent action performed by that process.

PowerShell Event ID 4104 was validated during telemetry testing. Its presence does not establish malicious PowerShell activity.

The available event records represent only the telemetry that was collected and preserved during the exercise.

## 5. Wazuh Telemetry Limitations

Wazuh was used as the centralised security monitoring platform.

The investigation verified relevant endpoint telemetry, including the examined Security Event ID 4663 record in the Wazuh raw archive.

However:

- Not every simulated action was independently verified against a corresponding Wazuh event.
- The existence of a Wazuh alert does not automatically establish malicious intent.
- FIM rule validation demonstrates configured monitoring behaviour, not complete coverage of all incident activity.
- Dashboard visibility and raw archive availability are separate validation conditions.

The findings therefore describe the telemetry actually examined rather than claiming complete monitoring coverage.

## 6. Prefetch Limitations

The Python Prefetch artefact was examined using PECmd version 2026.11.0.

Prefetch provides execution-related metadata but is not a complete application execution log.

The following limitations apply:

- Historical run counts do not represent the number of executions of the AEGIS simulator.
- Referenced files do not establish the exact sequence of application actions.
- Prefetch timestamps must be correlated with other evidence sources.
- The parser reported that it was not executed with administrative privileges.

The Prefetch findings are therefore treated as supporting evidence for application execution.

## 7. Amcache Limitations

The Amcache hive was processed using AmcacheParser version 2026.11.0.

Python-related metadata was observed in unassociated entries, but the available records did not establish a conclusive relationship with the incident-time Python interpreter execution.

The examined metadata did not provide a confirmed full executable path or an independently established hash correlation.

The parser also reported that it was not executed with administrative privileges.

Accordingly, Amcache findings are treated as inconclusive for direct incident-time execution attribution.

## 8. NTFS USN Journal Limitations

The available USN Journal export was collected after the simulated incident.

Its examined records began on 6 December 2026, whereas the controlled simulation occurred on 5 December 2026.

As a result:

- The examined export could not independently corroborate the incident-time file operations.
- It cannot establish that no file activity occurred during the incident.
- It represents journal records available during the later collection period.
- The absence of a relevant record in this export must not be interpreted as proof that an operation did not occur.

The USN Journal findings are therefore limited and are not used as conclusive evidence of the simulated file operations.

## 9. Hashing and Evidence Integrity Limitations

A SHA-256 hash was recorded for the exported USN Journal CSV.

A SHA-256 value was also recorded for the Python interpreter examined during the investigation.

These hashes serve different purposes:

- The USN Journal hash identifies the collected CSV export.
- The Python interpreter hash identifies the examined interpreter file.

The interpreter hash is not a malware indicator.

Not every artefact was independently hashed at the moment of acquisition. Therefore, the project does not claim complete cryptographic verification of every collected evidence item from acquisition through analysis.

## 10. Timeline Correlation Limitations

The consolidated timeline was created by correlating timestamps from multiple evidence sources.

Potential limitations include:

- Differences between event timestamp formats and time zones.
- Dependence on the accuracy of endpoint system time.
- Different recording mechanisms and event-generation delays.
- Incomplete availability of certain event sources.
- The possibility that some operations were not captured by the configured telemetry.

Correlated timestamps strengthen an interpretation when supported by matching process context and event details. Timestamp proximity alone does not prove causation.

## 11. Network Investigation Limitations

No packet capture or comprehensive network-flow investigation was performed.

Consequently, the project does not establish:

- Communication with an external command-and-control server.
- Data exfiltration.
- Remote attacker infrastructure.
- Lateral movement over the network.
- The presence or absence of malicious network connections.

No confirmed malicious IP address or domain was identified through the evidence examined.

## 12. Scope and Generalisation Limitations

Project AEGIS was conducted using a specific virtualised Windows endpoint and monitoring environment.

The results are specific to the tested configuration.

They should not automatically be generalised to:

- All Windows versions and editions.
- All enterprise endpoint configurations.
- Every ransomware family or attack technique.
- Every SIEM or endpoint detection platform.
- Production enterprise networks.

The exercise demonstrates a repeatable laboratory workflow rather than a universal detection benchmark.

## 13. Recommended Future Improvements

Future iterations could improve forensic coverage through:

1. Full forensic disk imaging before and after controlled activity.
2. Live memory acquisition and analysis.
3. Pre-incident and post-incident USN Journal preservation.
4. Systematic hashing of every collected evidence artefact.
5. Privileged execution of forensic parsing tools where required.
6. Network packet capture during controlled simulations.
7. Expanded Sysmon and Windows audit-policy coverage.
8. Independent validation of file operations against operating-system telemetry.
9. Automated timeline normalisation and correlation.
10. Repeatable experiments across multiple endpoint configurations.

These improvements are recommendations for future work and are not claimed as completed activities.

## 14. Final Statement

Project AEGIS successfully demonstrates a controlled endpoint DFIR workflow involving incident simulation, security telemetry validation, forensic artefact examination, timeline reconstruction, and evidence-based reporting.

The investigation conclusions are intentionally restricted to the available evidence.

No claim of actual ransomware infection, destructive encryption, data exfiltration, persistence, lateral movement, or command-and-control activity is made.

**Project:** Project AEGIS  
**Incident ID:** FCI-INC-001  
**Document:** Investigation Limitations  
**Classification:** Academic Cybersecurity Research and DFIR Lab  
**Status:** Final