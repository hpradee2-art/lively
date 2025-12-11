# Testing Protocol for DesiLiveness

This document defines the exact test matrix, procedures, and metrics for evaluating DesiLiveness.

## Test Matrix

### Device Matrix

| Device Manufacturer | Model | Android Version | CPU | RAM | Status |
|---------------------|-------|-----------------|-----|-----|--------|
| Samsung | Galaxy S21 | 12+ | Snapdragon 888 | 8GB | TODO |
| Google | Pixel 6 | 12+ | Tensor | 8GB | TODO |
| OnePlus | 9 Pro | 12+ | Snapdragon 888 | 12GB | TODO |
| Xiaomi | Mi 11 | 11+ | Snapdragon 888 | 8GB | TODO |
| Budget Device | TBD | 10+ | Mid-range | 4GB | TODO |

**Minimum Requirements:**
- Android 10 (API level 29)
- 4GB RAM
- Camera with 720p+ resolution
- ARM64 architecture

### Lighting Conditions

| Condition | Description | Lux Range | Status |
|-----------|-------------|-----------|--------|
| Indoor Bright | Well-lit office | 500-1000 | TODO |
| Indoor Normal | Standard room lighting | 200-500 | TODO |
| Indoor Dim | Low light | 50-200 | TODO |
| Outdoor Bright | Daylight, sunny | 10000+ | TODO |
| Outdoor Overcast | Cloudy day | 1000-5000 | TODO |
| Backlight | Face in shadow, bright background | Variable | TODO |

### Attack Types

| Attack Type | Description | Sample Count | APCER Target |
|-------------|-------------|--------------|--------------|
| Print Photo | High-res photo on paper | 200+ | < 1% |
| Print Screen | Photo displayed on screen | 200+ | < 2% |
| Video Replay | Video played on phone/tablet | 200+ | < 3% |
| 3D Mask | Silicone/plastic mask | 50+ | < 5% |
| Deepfake | AI-generated face swap | 100+ | < 5% |

### Demographics

| Category | Distribution | Notes |
|----------|--------------|-------|
| Age | 18-65 years | Balanced across ranges |
| Gender | 50% M, 50% F | Equal representation |
| Ethnicity | Diverse | Representative of target market |
| Skin Tone | Fitzpatrick I-VI | All skin tones included |

## Test Procedure

### 1. Bonafide Collection

1. **Setup**
   - Ensure proper lighting (indoor normal)
   - Position device at arm's length
   - Clear background

2. **Collection**
   - Record 5-second video per subject
   - Capture 3 videos per subject (different angles/expressions)
   - Total: 1000+ bonafide videos

3. **Quality Checks**
   - Face clearly visible
   - No motion blur
   - Adequate lighting
   - Face fills 30-70% of frame

### 2. Spoof Collection

1. **Print Attacks**
   - Print high-resolution photos (300+ DPI)
   - Test various paper types (glossy, matte)
   - Test various sizes (A4, smaller)

2. **Screen Replay**
   - Display photos/videos on various screens
   - Test different screen types (LCD, OLED)
   - Test different brightness levels

3. **3D Masks**
   - Use commercially available masks
   - Test different mask materials
   - Test different mask qualities

### 3. Test Execution

1. **Per Test Case**
   - Load test sample (bonafide or spoof)
   - Run inference 10 times
   - Record scores and decisions
   - Calculate metrics

2. **Metrics to Record**
   - Liveness score (0.0 to 1.0)
   - Binary decision (bonafide/spoof)
   - Inference latency (ms)
   - Memory usage (MB)
   - CPU/GPU utilization (%)

### 4. Evaluation Metrics

#### Primary Metrics

1. **APCER (Attack Presentation Classification Error Rate)**
   ```
   APCER = (Number of spoofs classified as bonafide) / (Total spoofs)
   Target: < 5%
   ```

2. **BPCER (Bona Fide Presentation Classification Error Rate)**
   ```
   BPCER = (Number of bonafide classified as spoof) / (Total bonafide)
   Target: < 1%
   ```

3. **EER (Equal Error Rate)**
   ```
   EER = Error rate when APCER = BPCER
   Target: < 3%
   ```

#### Secondary Metrics

- **Latency**: p50, p95, p99 (target: < 100ms p95)
- **Memory**: Peak memory usage (target: < 200MB)
- **Battery**: Impact per 1000 inferences (target: < 5% battery)

### 5. Test Results Template

```csv
test_id,device,lighting,attack_type,subject_id,score,decision,latency_ms,memory_mb,correct
001,Samsung_S21,indoor_normal,bonafide,subject_001,0.92,bonafide,45,120,true
002,Samsung_S21,indoor_normal,print_photo,attack_001,0.15,spoof,42,118,true
...
```

## Reporting

### Test Report Structure

1. **Executive Summary**
   - Overall performance metrics
   - Pass/fail status
   - Key findings

2. **Detailed Results**
   - Metrics by device
   - Metrics by attack type
   - Metrics by lighting condition
   - Confusion matrices
   - ROC curves

3. **Performance Analysis**
   - Latency analysis
   - Memory analysis
   - Battery impact
   - Edge cases

4. **Recommendations**
   - Areas for improvement
   - Known limitations
   - Deployment considerations

## Automation

### Automated Test Scripts

- `scripts/evaluate.sh`: Runs evaluation on test dataset
- `tests/test_inference.py`: Unit tests for inference
- `notebooks/02_model_training.ipynb`: Training and validation

### Continuous Testing

- GitHub Actions CI runs unit tests on every commit
- Performance benchmarks run on release candidates
- Full test matrix run before major releases

## Notes

- All tests must be reproducible
- Random seeds must be fixed
- Environment must be documented
- All results must be version controlled
- Test data must be properly anonymized

