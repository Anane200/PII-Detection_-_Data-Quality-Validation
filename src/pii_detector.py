import pandas as pd
import re

def detect_pii(df, output_path):
    """
    Detects PII in the dataframe using patterns and column names.
    """
    report_lines = []
    report_lines.append("PII DETECTION REPORT")
    report_lines.append("======================")
    report_lines.append("")
    
    report_lines.append("RISK ASSESSMENT:")
    report_lines.append("- HIGH: Names, emails, phone numbers, addresses, dates of birth")
    report_lines.append("- MEDIUM: Income (financial sensitivity)")
    report_lines.append("")

    report_lines.append("DETECTED PII:")
    
    # Simple regex patterns
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    phone_pattern = r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    
    pii_counts = {
        'Emails': 0,
        'Phone numbers': 0,
        'Addresses': 0,
        'Dates of birth': 0
    }

    # Helper to count matches in a column
    def count_matches(series, pattern):
        return series.astype(str).str.contains(pattern,  regex=True).sum()

    if 'email' in df.columns:
        pii_counts['Emails'] = count_matches(df['email'], email_pattern)
        
    if 'phone' in df.columns:
        pii_counts['Phone numbers'] = count_matches(df['phone'], phone_pattern)
        
    if 'address' in df.columns:
        # Address is harder to regex, assume non-null address column contains addresses
        pii_counts['Addresses'] = df['address'].notnull().sum()
        
    if 'date_of_birth' in df.columns:
        pii_counts['Dates of birth'] = df['date_of_birth'].notnull().sum()

    for pii_type, count in pii_counts.items():
        # Avoid division by zero
        total = len(df)
        pct = (count / total * 100) if total > 0 else 0
        report_lines.append(f"- {pii_type} found: {count} ({pct:.0f}%)")
    
    report_lines.append("")
    report_lines.append("EXPOSURE RISK:")
    report_lines.append("If this dataset were breached, attackers could:")
    report_lines.append("- Phish customers (have emails)")
    report_lines.append("- Spoof identities (have names + DOB + address)")
    report_lines.append("- Social engineer (have phone numbers)")
    report_lines.append("")
    report_lines.append("MITIGATION: Mask all PII before sharing with analytics teams")

    report_content = "\n".join(report_lines)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(report_content)
        
    print(f"PII detection report generated at {output_path}")
    return report_content
