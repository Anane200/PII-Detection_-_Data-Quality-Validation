# Data Validation & PII Masking Pipeline

A comprehensive Python-based data pipeline for cleaning, validating, and masking customer data with a focus on data quality and privacy governance.

## 🎯 Overview

This project implements an end-to-end data processing pipeline that:
- **Loads** raw customer data from CSV files
- **Analyzes** data quality and identifies anomalies
- **Detects** Personally Identifiable Information (PII)
- **Validates** data against schema and business rules
- **Cleans** data by standardizing formats and handling missing values
- **Masks** sensitive PII to enable safe data sharing

Perfect for data engineering teams that need to prepare customer data for analytics while maintaining GDPR/CCPA compliance.

## 🚀 Key Features

- **Data Quality Analysis**: Comprehensive exploratory analysis identifying missing values, format inconsistencies, and data anomalies
- **PII Detection**: Identifies direct identifiers (names, emails, phone numbers, addresses) and quasi-identifiers (DOB, zip codes)
- **Data Cleaning**: Standardizes formats (phone numbers, dates, names) and handles missing values intelligently
- **Multi-Stage Validation**: Validates raw data before and after cleaning to ensure data integrity
- **PII Masking**: Securely masks sensitive fields while preserving data structure for analytics
- **Comprehensive Reporting**: Generates detailed logs and reports at each pipeline stage

## 📁 Project Structure

```
.
├── pipeline.py                          # Main orchestration script
├── customers_raw.csv                    # Input raw customer data
├── src/
│   ├── data_loader.py                   # CSV data loading utility
│   ├── data_quality_analyzer.py         # Quality metrics & anomaly detection
│   ├── pii_detector.py                  # PII pattern recognition
│   ├── validator.py                     # Schema & business rule validation
│   ├── data_cleaner.py                  # Data standardization & imputation
│   └── masker.py                        # PII masking logic
├── outputs/
│   ├── customers_cleaned.csv            # Cleaned dataset
│   ├── customers_masked.csv             # PII-masked dataset
│   ├── data_quality_report.txt          # Quality metrics
│   ├── pii_detection_report.txt         # Detected PII fields
│   ├── validation_results_raw.txt       # Pre-cleaning validation
│   ├── validation_results_cleaned.txt   # Post-cleaning validation
│   ├── cleaning_log.txt                 # Cleaning transformations
│   ├── masked_sample.txt                # Sample of masked data
│   └── pipeline_execution_report.txt    # Overall execution summary
└── reflection.md                        # Project insights & lessons learned
```

## 📋 Prerequisites

- Python 3.7+
- pandas
- re (standard library)

## 🔧 Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd data-validation
```

2. Install dependencies:
```bash
pip install pandas
```

## ▶️ Usage

Run the complete pipeline:

```bash
python pipeline.py
```

The pipeline will:
1. Load data from `customers_raw.csv`
2. Generate quality analysis report
3. Detect and document all PII
4. Validate raw data
5. Clean and standardize all fields
6. Validate cleaned data
7. Mask sensitive PII
8. Output cleaned and masked datasets with comprehensive reports

All outputs are saved to the `outputs/` directory.

## 📊 Pipeline Stages

### 1. **Data Loading**
- Reads CSV files with pandas
- Preserves raw data types for full analysis
- Handles missing file scenarios gracefully

### 2. **Quality Analysis**
Identifies and reports on:
- Missing values (count & percentage)
- Duplicate rows
- Inconsistent formatting (phone, dates, names)
- Invalid enum values
- Data type mismatches

### 3. **PII Detection**
Detects:
- **Direct Identifiers**: Full names, email addresses, phone numbers, physical addresses
- **Quasi-Identifiers**: Dates of birth (combinable with other fields for re-identification)
- Provides context on sensitivity and potential misuse

### 4. **Validation (Pre-Cleaning)**
Checks for:
- Required fields presence
- Format compliance (email, phone, date patterns)
- Value ranges and constraints
- Type consistency

### 5. **Data Cleaning**
Normalizes:
- **Phone Numbers**: `(123) 456-7890` → `123-456-7890`
- **Dates**: Mixed formats → `YYYY-MM-DD`
- **Names**: Inconsistent casing → Title Case
- **Missing Values**: Nulls → `[UNKNOWN]` or domain-appropriate defaults

### 6. **Validation (Post-Cleaning)**
Verifies cleaning success and ensures:
- All transformations were applied correctly
- No data corruption occurred
- Schema compliance maintained

### 7. **PII Masking**
Replaces sensitive fields:
- Names → `[MASKED_NAME]`
- Emails → `[MASKED_EMAIL]`
- Phone Numbers → `[MASKED_PHONE]`
- Addresses → `[MASKED_ADDRESS]`

## 📈 Output Files

| File | Purpose |
|------|---------|
| `customers_cleaned.csv` | Standardized, validated customer data ready for analysis |
| `customers_masked.csv` | Cleaned data with PII masked for safe sharing |
| `data_quality_report.txt` | Detailed quality metrics and anomaly detection |
| `pii_detection_report.txt` | Inventory of detected PII fields and sensitivity levels |
| `validation_results_raw.txt` | Pre-cleaning validation failures and warnings |
| `validation_results_cleaned.txt` | Post-cleaning validation status |
| `cleaning_log.txt` | Detailed log of all cleaning transformations applied |
| `masked_sample.txt` | Sample rows showing masked data format |
| `pipeline_execution_report.txt` | Overall execution timeline and status |

## 🔒 Data Privacy & Governance

### Masking Strategy
- **Utility vs. Privacy Trade-off**: Masking enables GDPR/CCPA compliance but limits age-based segmentation and customer outreach
- **Recommended Deployment**: 
  - Keep raw data in secured **operations environment** with strict role-based access control
  - Use masked data in **analytics environments** for broad access
  - Implement audit logging for raw data access

### Data Sensitivity Classification
- **High**: Full names, email addresses, phone numbers, addresses (direct identifiers)
- **Medium**: Date of birth, zip codes (quasi-identifiers; risky in combination)
- **Low**: Account status, income (if anonymized)

## 📝 Data Quality Issues & Fixes

### Common Issues Handled

1. **Inconsistent Phone Formats**
   - Problem: `123.456.7890`, `123 456 7890`, `+1-123-456-7890`
   - Solution: Regex-based normalization to `XXX-XXX-XXXX`

2. **Invalid Date Values**
   - Problem: `"invalid_date"` strings, mixed separators (/, -)
   - Solution: Flexible parsing with fallback to null

3. **Missing Values**
   - Problem: NULL/NaN in critical fields
   - Solution: Replace with `[UNKNOWN]` for strings, `0` for numeric (documented in analysis)

4. **Inconsistent Capitalization**
   - Problem: "PATRICIA", "wilson", "Mary"
   - Solution: Title-case normalization

5. **Invalid Enums**
   - Problem: Account status values outside allowed set
   - Solution: Flag and require manual review/correction

## 🎓 Lessons Learned

- **Data is dirtier than expected**: "Clean" CSVs often contain malformed entries
- **Regex is powerful but brittle**: Phone/email variants are infinite; patterns need constant tuning
- **Order matters**: Validate before AND after cleaning for full visibility
- **Communication is critical**: Default values (e.g., income=0) must be well-documented
- **Privacy governance is complex**: Technical masking is only part of the solution; process and access control are equally important

## 🤝 Contributing

To extend this pipeline:

1. Add new validation rules in `src/validator.py`
2. Implement additional cleaning logic in `src/data_cleaner.py`
3. Extend PII detection patterns in `src/pii_detector.py`
4. Update pipeline stages in `pipeline.py`

## 📄 License

[Add your license here]

## 📧 Contact

[Add contact information here]

---

**Last Updated**: February 2026
