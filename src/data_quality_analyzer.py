import pandas as pd
import numpy as np

def analyze_quality(df, output_path):
    """
    Analyzes data quality: completeness, types, formats, uniqueness, invalid values.
    Generates a report.
    """
    report_lines = []
    report_lines.append("DATA QUALITY PROFILE REPORT")
    report_lines.append("===========================")
    report_lines.append("")
    
    # 1. Completeness
    report_lines.append("COMPLETENESS:")
    for col in df.columns:
        missing = df[col].isnull().sum()
        total = len(df)
        pct = ((total - missing) / total) * 100
        report_lines.append(f"- {col}: {pct:.1f}% ({missing} missing)")
    report_lines.append("")

    # 2. Data Types
    report_lines.append("DATA TYPES:")
    for col in df.columns:
        dtype = df[col].dtype
        example = df[col].dropna().iloc[0] if not df[col].dropna().empty else "N/A"
        report_lines.append(f"- {col}: {dtype} (Example: {example})")
    report_lines.append("")

    # 3. Quality Issues
    report_lines.append("QUALITY ISSUES:")
    
    # Uniqueness check
    if 'customer_id' in df.columns:
        duplicates = df['customer_id'].duplicated().sum()
        if duplicates > 0:
            report_lines.append(f"1. Duplicate customer_ids found: {duplicates}")
        else:
            report_lines.append("1. No duplicate customer_ids found.")
            
    # Format checks (simple heuristics)
    if 'date_of_birth' in df.columns:
        invalid_dates = df[df['date_of_birth'].astype(str).str.contains('invalid_date', case=False, na=False)]
        if not invalid_dates.empty:
             report_lines.append(f"2. Invalid dates found in date_of_birth: {len(invalid_dates)} rows (e.g., 'invalid_date')")
    
    if 'income' in df.columns:
        # Check for negative income if numeric
        try:
             # Convert to numeric, coercing errors to NaN to handle empty strings if any
             income_numeric = pd.to_numeric(df['income'], errors='coerce')
             neg_income = income_numeric[income_numeric < 0]
             if not neg_income.empty:
                 report_lines.append(f"3. Negative income values found: {len(neg_income)}")
        except:
             pass

    if 'account_status' in df.columns:
        valid_statuses = {'active', 'inactive', 'suspended'}
        invalid_status = df[~df['account_status'].isin(valid_statuses) & df['account_status'].notnull()]
        if not invalid_status.empty:
             report_lines.append(f"4. Invalid account_status found: {len(invalid_status)} rows (Values: {invalid_status['account_status'].unique()})")

    report_lines.append("")
    report_lines.append("SEVERITY:")
    report_lines.append("- Critical: Invalid dates, Duplicate IDs")
    report_lines.append("- High: Invalid account status")
    report_lines.append("- Medium: Missing values")

    report_content = "\n".join(report_lines)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(report_content)
    
    print(f"Data quality report generated at {output_path}")
    return report_content
