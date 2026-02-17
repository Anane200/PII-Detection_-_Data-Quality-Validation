# Part 7: Reflection & Governance

## Data Quality Issues & Remediation

### Top 5 Data Quality Issues Found
1. **Inconsistent Phone Formats**: Phone numbers appeared with dots, variable spacing, and missing hyphens.
2. **Invalid Date Values**: The `date_of_birth` column contained "invalid_date" strings and mixed formats (slashes vs. dashes).
3. **Missing Data**: Critical fields like `address`, `income`, and `account_status` had null values.
4. **Inconsistent Capitalization**: Names (e.g., "PATRICIA", "wilson") were not consistently title-cased.
5. **Invalid Account Status**: Encountered statuses outside the allowed enum values (e.g., potentially "unknown" or empty).

### Fixes Employed
- **Normalization**: Regex-based substitution was used to standard phone numbers to `XXX-XXX-XXXX`. Dates were parsed flexibly and reformatted to `YYYY-MM-DD`.
- **Imputation**: Missing strings were replaced with `[UNKNOWN]` to distinguish them from valid data while preserving the row. Missing numeric values (income) were defaulted to 0. Is this ideal? Probably not for analysis, but better than crashing the pipeline.
- **Formatting**: Title-casing was applied to all name fields.
- **Filtering/Flagging**: Rows with "invalid_date" were effectively nulled out in the cleaning step (resulting in missing DOB) rather than left as garbage strings.

### Impact
The cleaning process successfully standardized the dataset, making it SQL-compliant (consistent types) and analysis-ready. However, filling missing interactions with placeholders reduces the distinctiveness of the data. Use of default values (income=0) must be communicated to analysts to avoid skewing averages.

## PII Risk Assessment & Masking

### Detected PII
- **Direct Identifiers**: Full Names, Email Addresses, Phone Numbers, Physical Addresses.
- **Quasi-Identifiers**: Date of Birth (combined with Zip code from address could uniquely identify individuals).

### Sensitivity
This data constitutes a "Gold Standard" identity set. If leaked, it enables:
- **Identity Theft**: Opening fraudulent accounts using Name + DOB + Address.
- **Phishing**: Targeted attacks using Email + Name.
- **Social Engineering**: Using Phone/Address to verify fake authority.

### Masking Trade-offs
**Trade-off**: Utility vs. Privacy.
- **Utility Loss**: Marketing cannot segment by exact age (only year, if preserved) or location (address masked). Customer support cannot contact users (email/phone masked).
- **Benefit**: Compliance (GDPR/CCPA) and reduced liability.
- **Recommendation**: Masking is essential for *analytics* environments. The raw unmasked data should only be accessible in a secured *operational* environment with strict RBAC.

## Validation & Operations

### Validation Strategy
- **Success**: The validators successfully caught format violations and missing values.
- **Gaps**: Simple regex doesn't verify if an email *actually exists*, just that it looks like one. "Income > 0" doesn't catch unrealistic outliers (e.g., $5/year).
- **Improvement**: Implement cross-field validation (e.g., if `account_status` is 'active', `created_date` must be present).

### Operationalizing the Pipeline
- **Frequency**: Run on-demand for batch uploads, or trigger-based when new files land in S3/Blob storage.
- **Failure Handling**: 
    - **Warn**: For fixable issues (formatting).
    - **Block**: For schema violations (missing columns) or excessive failure rates (>10%).
- **Notifications**: Slack/Email alerts to Data Engineering team on pipeline failure.

## Lessons Learned
- **Data is dirtier than expected**: "Clean" CSVs often contain "invalid_date" strings that break standard parsers.
- **Regex is powerful but brittle**: Phone variants are infinite; regex needs constant tuning.
- **Order matters**: validating *before* cleaning shows you the mess; validating *after* proves the fix. Both are necessary.
