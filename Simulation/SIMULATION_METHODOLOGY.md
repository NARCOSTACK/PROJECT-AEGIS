# PROJECT AEGIS
# Controlled Ransomware-Like Activity Simulation
## Simulation Methodology and Experimental Documentation

---

## 1. Introduction

Project AEGIS includes a controlled ransomware-like activity simulation designed to generate observable endpoint and filesystem activity within an isolated Windows laboratory environment.

The simulation was developed to support the investigation of suspicious process execution, file access, file modification, simulated file renaming, and security event generation.

The objective was not to develop or deploy actual ransomware. Instead, the experiment reproduced selected observable behaviours associated with ransomware incidents using harmless operations on disposable working copies of fictional business documents.

The generated activity was subsequently examined through Windows Security auditing, Sysmon telemetry, Wazuh event collection, and selected digital forensic artefacts.

## 2. Simulation Objectives

The primary objectives were

1. Reconstruct selected ransomware-like file activity in a controlled environment.
2. Generate observable endpoint telemetry during the simulation.
3. Examine how Windows records process execution and object access.
4. Validate the collection of relevant security events through Wazuh.
5. Generate a structured simulation activity log.
6. Correlate simulator records with independent endpoint telemetry.
7. Support subsequent forensic timeline reconstruction.
8. Demonstrate a safe and reproducible incident investigation workflow.

## 3. Experimental Environment

The simulation was performed within the Project AEGIS virtual laboratory.

 Component  Configuration 
------
 Target endpoint  FORGECORE-WIN11 
 Operating system  Windows 11 24H2 
 Simulation language  Python 
 Python interpreter  Python 3.13 
 SIEM platform  Wazuh 
 Endpoint monitoring  Sysmon 
 Security auditing  Windows Advanced Audit Policy 
 Incident identifier  FCI-INC-001 
 Experiment  Experiment 2 
 Incident date  5 December 2026 

The experiment was conducted on the Windows endpoint with monitoring enabled.

## 4. Simulation Safety Design

The simulation was designed with explicit safety restrictions.

The following safeguards were maintained

- Only fictional business documents and disposable working copies were used.
- Original business-data files were retained.
- No actual ransomware payload was deployed.
- No real encryption algorithm was used to encrypt the test files.
- No destructive deletion of original files was performed.
- File renaming was used only to create a simulated locked-file appearance.
- No persistence mechanisms were implemented.
- No lateral movement was implemented.
- No command-and-control communication was implemented.
- No propagation functionality was implemented.

The experiment was intended exclusively for defensive cybersecurity education and forensic investigation.

## 5. Incident Scenario

### 5.1 Fictional Organization

Organization ForgeCore Industries

ForgeCore Industries represents a fictional manufacturing organization used to provide an enterprise context for the investigation.

The simulated incident involved suspicious activity affecting departmental business documents on a Windows endpoint.

### 5.2 Incident Identification

 Attribute  Value 
------
 Incident ID  FCI-INC-001 
 Incident name  Suspected Ransomware Activity 
 Endpoint  FORGECORE-WIN11 
 Incident date  5 December 2026 
 Simulation experiment  Experiment 2 
 Simulation classification  Controlled ransomware-like activity 

### 5.3 Working Directory

The Experiment 2 simulation workspace was maintained under

`CAEGISIncident-01SimulationExperiment-02`

The experiment used disposable working copies stored in the designated working-files directory.

The simulation script was

`AEGIS_Experiment2_Simulator.py`

The structured activity log was

`AEGIS_Experiment2_Log.jsonl`

## 6. Test Data

Five fictional departmental documents were used as test data.

 Department  Test document 
------
 Finance  Q4_Financial_Report.txt.txt 
 Human Resources  Employee_Records.txt.txt 
 Legal  Vendor_Service_Agreement.txt.txt 
 Management  Internal_Management_Memo.txt.txt 
 Operations  Production_Inventory_Report.txt.txt 

These documents represented typical enterprise information assets.

Disposable working copies were used during the experiment to avoid modifying the original business-data files.

## 7. Simulation Execution Methodology

The experiment was executed through a Python simulation script.

The workflow consisted of the following stages.

### 7.1 Process Execution

The simulation script was executed using the Python interpreter installed on the Windows endpoint.

The execution generated process-creation telemetry that could be examined through Sysmon.

The relevant process was

`CProgram FilesPython313python.exe`

The execution was recorded under the Windows user account used for the laboratory experiment.

### 7.2 File Read Operations

The simulator accessed five disposable departmental working copies.

These operations represented the file-access stage of the controlled scenario.

The operations were recorded in the structured JSONL simulation log.

### 7.3 Harmless File Modification

The simulator appended harmless marker content to the five working copies.

This activity generated file modification behaviour for subsequent monitoring and investigation.

The operation did not involve actual encryption.

### 7.4 Simulated File Renaming

The five working copies were renamed using the suffix

`.locked-simulated`

This naming convention represented a simulated locked-file appearance.

The extension was only a marker used for the controlled experiment.

It did not indicate that the contents of the files had been encrypted.

### 7.5 Simulation Note Creation

The simulator created a note file

`AEGIS_SIMULATION_NOTE.txt`

The file served as an identifiable artefact associated with the controlled simulation.

Its creation provided an additional object for examination through Windows auditing and forensic analysis.

## 8. Simulation Activity Log

The simulator generated a structured JSON Lines (JSONL) activity log.

The file was

`AEGIS_Experiment2_Log.jsonl`

Each JSONL record represented a documented simulation operation.

The log contained 16 records.

 Activity  Number of records 
------
 File reads  5 
 Harmless marker appends  5 
 Simulated file renames  5 
 Simulation note creation  1 
 Total  16 

The structured activity log provided a record of the operations performed by the simulation script.

It was later used as a supporting source during evidence correlation.

## 9. Endpoint Telemetry Generated

The controlled simulation was performed while endpoint monitoring and Windows auditing were configured.

The principal telemetry sources included

### 9.1 Sysmon Event ID 1 — Process Creation

Sysmon recorded the execution of the Python interpreter associated with the simulation.

The observed process information included

- Image `CProgram FilesPython313python.exe`
- Command line `python AEGIS_Experiment2_Simulator.py`
- Process ID 2364 (decimal)
- Process ID in hexadecimal `0x93c`
- Parent process `cmd.exe`
- Execution time 5 December 2026, approximately 192819 IST

This event supported reconstruction of the simulation process execution.

### 9.2 Windows Security Event ID 4663 — Object Access

Windows Security auditing generated Event ID 4663 records for audited object-access operations.

A relevant event associated with the simulation note was observed at approximately

5 December 2026, 192835 IST

The event was associated with process ID `0x93c`.

This event supported examination of audited object access.

Event ID 4663 does not independently establish that file contents were modified. Its interpretation requires examination of the access information and correlation with other evidence.

### 9.3 PowerShell Event ID 4104

PowerShell Script Block Logging was also validated during the laboratory work.

Event ID 4104 provided visibility into recorded PowerShell script-block activity.

It was examined as part of the endpoint telemetry validation and investigation workflow.

### 9.4 Wazuh Event Collection

The Wazuh agent collected configured endpoint telemetry and forwarded relevant records to the Wazuh manager.

Selected Windows Security event records were verified in the Wazuh raw event archives.

This provided evidence that the centralized monitoring infrastructure received relevant endpoint telemetry.

## 10. Evidence Correlation

The experiment supported correlation between multiple sources.

The principal correlation points included

 Evidence source  Observation  Investigative value 
---------
 Simulator JSONL  16 documented operations  Records intended simulation activity 
 Sysmon Event ID 1  Python process execution  Identifies the simulation process 
 Security Event ID 4663  Audited object access  Supports fileobject access examination 
 Wazuh raw archives  Selected endpoint events received  Supports centralized collection validation 
 Prefetch  Python execution timing  Provides supporting execution evidence 

The correlation between the simulator log, Sysmon process creation, and Windows Security auditing provided the strongest reconstruction of the controlled experiment.

Each source was interpreted according to its own evidentiary limitations.

## 11. Simulation Results

The Experiment 2 simulation completed its intended controlled operations.

The principal results were

1. Five disposable departmental working copies were accessed.
2. Five working copies received harmless marker modifications.
3. Five working copies were renamed using the `.locked-simulated` suffix.
4. One simulation note was created.
5. Sixteen structured JSONL records were generated.
6. Sysmon process-creation telemetry was observed.
7. Windows Security object-access records were observed.
8. Selected endpoint telemetry was verified in Wazuh raw archives.
9. Supporting forensic artefacts were subsequently examined.

The experiment demonstrated that a controlled ransomware-like activity scenario could generate multiple observable sources of evidence for a DFIR investigation.

## 12. Safety Verification

The simulation was deliberately limited to harmless file operations.

The following distinctions are important

 Activity  Experiment result 
------
 Actual file encryption  Not performed 
 Destructive deletion  Not performed 
 Original business-data destruction  Not performed 
 Simulated file renaming  Performed 
 Harmless marker modification  Performed 
 Simulation note creation  Performed 
 Persistence  Not implemented 
 Lateral movement  Not implemented 
 Command-and-control  Not implemented 
 Network propagation  Not implemented 

The experiment therefore represents controlled ransomware-like activity reconstruction, not a real ransomware infection.

## 13. Experimental Limitations

The experiment has several limitations

1. Only one Windows endpoint was used.
2. The scenario was controlled and did not involve a real ransomware sample.
3. The test data consisted of fictional departmental documents.
4. The simulation did not perform actual encryption.
5. The JSONL log records simulator operations and is not independent proof of every operating-system event.
6. Windows Security Event ID 4663 records audited object access, not necessarily content modification.
7. Endpoint telemetry depended on the configured monitoring and audit policies.
8. The experiment was not designed to measure detection accuracy across multiple ransomware families.
9. No statistical performance evaluation was conducted.
10. The experiment does not establish that the observed telemetry would be identical in other Windows environments.

These limitations restrict the conclusions to the controlled laboratory scenario.

## 14. Reproducibility Considerations

The experiment can be studied and reproduced in an appropriately isolated Windows laboratory.

Before conducting a reproduction

- Use a virtual machine or dedicated test environment.
- Use disposable test documents.
- Preserve original data.
- Enable the required endpoint monitoring and audit policies.
- Record the system configuration and experiment timestamp.
- Preserve the simulator log and relevant endpoint events.
- Calculate cryptographic hashes for evidence files where appropriate.
- Avoid executing unreviewed scripts on production systems.

The original experiment records should be retained separately from any subsequent reproduction.

## 15. Conclusion

Project AEGIS Experiment 2 successfully reconstructed selected ransomware-like file operations in a controlled Windows laboratory environment.

The experiment generated structured simulator records and corresponding endpoint telemetry that supported subsequent forensic examination.

The integration of Python-based simulation, Windows Security auditing, Sysmon, Wazuh, and Windows forensic artefacts provided a practical foundation for investigating suspicious file activity.

The experiment demonstrated the importance of collecting and correlating multiple evidence sources rather than relying on a single event or forensic artefact.

The results remain limited to the controlled scenario and do not establish the behaviour or detection effectiveness of real-world ransomware.

---

Project AEGIS  
Organization ForgeCore Industries (Fictional)  
Incident ID FCI-INC-001  
Endpoint FORGECORE-WIN11  
Experiment Experiment 2  
Incident Date 5 December 2026  
Document Simulation Methodology and Experimental Documentation  
Classification Academic Cybersecurity Research and DFIR Lab  
Status Final