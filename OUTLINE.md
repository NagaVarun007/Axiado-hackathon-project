## Team Name
AnamolyzeAI

## Team Members
- Sandeep Reddy Potula
- Dilip Kumar Kasina
- Naga Varun Bathina


## Focus Area
Security & Integrity (extended to include real-time AI-driven behavioral monitoring and firmware integrity validation for BMC systems)

## Problem Statement
Baseboard Management Controllers (BMCs) are critical components in server infrastructure but have increasingly become a target for sophisticated cyberattacks, including supply chain compromises, rootkits, and zero-day exploits. Traditional defenses such as cryptographic verification are necessary but insufficient to detect in-flight or runtime compromises.

This project proposes a system-level solution that leverages machine learning to monitor BMC behavior in real time and validates firmware integrity to detect unauthorized activity before it causes damage. The system simulates a complete detection pipeline, suitable for eventual integration into embedded or hardware-secured environments, without requiring physical BMC hardware.

## Project Overview
We are developing a simulated AI-powered intrusion detection and firmware integrity verification system for BMCs. The system includes runtime monitoring, network anomaly detection, cryptographic hash checks, and an optional ML-enhanced firmware analysis module. All components are designed with embedded feasibility in mind and aim to reflect Axiado's mission of AI-driven, platform-anchored security.

## Key Features

### 1. Simulated BMC Telemetry Generator
- Simulates realistic runtime metrics including CPU usage, memory activity, system calls, and flash write events
- Includes both baseline (normal) and adversarial (anomalous) behavior scenarios

### 2. Network Traffic Simulator
- Generates log data mimicking BMC communication patterns
- Simulates benign and malicious traffic flows (e.g., command-and-control communication or exfiltration attempts)

### 3. AI-Based Anomaly Detection
- Utilizes an Autoencoder or Isolation Forest to detect deviations in runtime and network behavior
- Trained exclusively on clean data to identify unknown or zero-day behaviors

### 4. Firmware Integrity Verification
- Performs SHA-256 hash validation of simulated firmware images
- Includes optional ML-based analysis to detect anomalies via entropy variance or byte pattern deviations

### 5. Unified Alerting and Risk Response Layer
- Generates alerts with timestamps, risk scores, and suggested mitigation actions
- Designed to correlate behavior anomalies with firmware violations for stronger confidence

### 6. Visualization Dashboard (Optional)
- Built with Streamlit or Flask
- Displays system metrics, real-time alerts, and firmware trust status

## Technical Workflow Summary

1. **Data Collection**: Simulated BMC telemetry, firmware images, and network logs
2. **Feature Extraction**: Extracts metrics including CPU/memory trends, syscall patterns, network flow stats, and firmware entropy
3. **Anomaly Detection**:
   - Behavioral analysis via machine learning
   - Firmware validation via hashing and optional entropy inspection
4. **Alerting and Response**:
   - Logs alerts when anomalies or tampering are detected
   - Optionally recommends mitigation actions (e.g., firmware rollback, network isolation)
5. **Visualization**:
   - Displays incident timelines, metrics, and system health (if dashboard is implemented)


## Proposed Architecture : 

<img width="597" height="643" alt="image" src="https://github.com/user-attachments/assets/8275f7b5-618a-4205-bbd4-8684b6f94912" />


## Expected Deliverables

- Fully functioning anomaly detection engine for simulated BMC and network data
- Demonstration of firmware integrity checking through cryptographic comparison
- Alert generation based on threat detection
- (Optional) Dashboard to display system state and alert history
- Well-documented workflow and architecture, emphasizing extensibility and real-world applicability

## Justification and Alignment with Sponsor Objectives

This project directly addresses critical pain points in BMC platform security, aligning with Axiado’s vision of proactive, AI-driven threat detection. It showcases how lightweight machine learning techniques can be used in concert with cryptographic validation to enhance firmware-level and runtime protection. While implemented entirely in simulation, the system is designed with deployment feasibility in mind for secure SoCs and hardware-enforced environments.

## Technologies Used

- Python
- scikit-learn, PyTorch (ML models)
- psutil, Scapy (simulation tools)
- Streamlit or Flask (optional visualization)
- SHA-256 (firmware hash verification)

## Project Scope and Constraints

- No real BMC hardware is used; all data is simulated
- Model design emphasizes low memory and compute footprint suitable for edge deployment
- The firmware ML entropy model is optional and subject to time availability

## Future Work

- Expansion to support Redfish protocol-specific intrusion detection
- Integration with a trusted platform module (TPM) for secure hash storage
- Deployment to embedded environments using on-chip neural engines

