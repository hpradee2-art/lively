# STQC Readiness Checklist

This document outlines the requirements and documentation needed for STQC (Standardisation Testing and Quality Certification) readiness for DesiLiveness.

## Required Documents

### 1. Technical Documentation
- [ ] System architecture diagram (see `architecture.md`)
- [ ] Algorithm description and mathematical formulation
- [ ] Model specifications (architecture, parameters, training data)
- [ ] Performance metrics and evaluation results
- [ ] API documentation (if applicable)

### 2. Testing Documentation
- [ ] Test protocol document (see `testing_protocol.md`)
- [ ] Test results report with metrics (APCER, BPCER, EER)
- [ ] Device compatibility matrix
- [ ] Performance benchmarks (latency, memory usage)
- [ ] Edge case handling documentation

### 3. Reproducibility
- [ ] Training scripts and configuration files
- [ ] Dataset preparation scripts
- [ ] Model export scripts
- [ ] Evaluation scripts
- [ ] Seed values and random state documentation
- [ ] Environment setup instructions (requirements.txt)

### 4. Logs and Artifacts
- [ ] Training logs (loss curves, metrics over epochs)
- [ ] Validation logs
- [ ] Test execution logs
- [ ] Model checkpoints (best model, final model)
- [ ] TFLite model artifacts

### 5. Compliance Documents
- [ ] Privacy policy (data handling, on-device processing)
- [ ] Security assessment report
- [ ] Consent templates for data collection (if applicable)
- [ ] Data retention policy
- [ ] User data deletion procedures

### 6. Device Matrix
- [ ] List of tested devices (manufacturer, model, Android version)
- [ ] Performance metrics per device
- [ ] Known issues and limitations per device
- [ ] Minimum system requirements

### 7. Attack Scenarios
- [ ] List of attack types tested:
  - [ ] Print attacks (photo, paper)
  - [ ] Screen replay attacks
  - [ ] 3D mask attacks
  - [ ] Video replay attacks
  - [ ] Deepfake attacks (if applicable)
- [ ] Attack success rates (APCER per attack type)

### 8. Sample Consent Templates
- [ ] Data collection consent form
- [ ] Image/video usage consent
- [ ] Privacy notice
- [ ] Terms of service (if applicable)

## Metrics to Report

### Primary Metrics
- **APCER** (Attack Presentation Classification Error Rate): < 5% target
- **BPCER** (Bona Fide Presentation Classification Error Rate): < 1% target
- **EER** (Equal Error Rate): < 3% target

### Secondary Metrics
- Inference latency (p50, p95, p99)
- Memory footprint
- Battery impact
- CPU/GPU utilization

## Testing Requirements

1. **Dataset Requirements**
   - Minimum 1000 bonafide samples
   - Minimum 1000 spoof samples (across attack types)
   - Diverse demographics (age, gender, ethnicity)
   - Various lighting conditions
   - Multiple devices for capture

2. **Test Protocol**
   - Follow ISO/IEC 30107-3 standards
   - Document all test conditions
   - Record all metrics systematically
   - Maintain audit trail

3. **Reproducibility**
   - All scripts must be version controlled
   - All hyperparameters must be documented
   - Random seeds must be fixed
   - Environment must be reproducible

## Submission Checklist

Before submitting for STQC certification:

- [ ] All required documents are complete
- [ ] All tests have been executed and documented
- [ ] Results meet target metrics
- [ ] Code is properly versioned and tagged
- [ ] Documentation is reviewed and accurate
- [ ] Privacy and security assessments are complete
- [ ] Consent templates are legally reviewed (if applicable)

## Notes

- STQC requirements may vary by region and use case
- Consult with STQC certification body for specific requirements
- Keep all documentation up to date as system evolves
- Maintain version control for all artifacts

