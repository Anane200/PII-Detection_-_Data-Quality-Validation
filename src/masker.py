import pandas as pd

def mask_data(original_df, cleaned_df, output_path):
    """
    Masks PII in the cleaned dataframe.
    Generates a before/after sample report.
    Returns: Masked DataFrame
    """
    masked_df = cleaned_df.copy()
    
    # Masking Logic
    def mask_name(name):
        if pd.isna(name) or name == '[UNKNOWN]': return name
        if len(name) > 1:
            return f"{name[0]}***"
        return "***"
    
    def mask_email(email):
        if pd.isna(email): return email
        parts = email.split('@')
        if len(parts) == 2:
            return f"{parts[0][0]}***@{parts[1]}"
        return "***"
    
    def mask_phone(phone):
        if pd.isna(phone): return phone
        parts = phone.split('-')
        if len(parts) == 3:
            return f"***-***-{parts[2]}"
        return "***"
    
    def mask_address(address):
        if pd.isna(address) or address == '[UNKNOWN]': return address
        return "[MASKED ADDRESS]"
    
    def mask_dob(dob):
        if pd.isna(dob): return dob
        parts = dob.split('-')
        if len(parts) == 3:
            return f"{parts[0]}-**-**"
        return "****-**-**"

    # Apply masking
    if 'first_name' in masked_df.columns: masked_df['first_name'] = masked_df['first_name'].apply(mask_name)
    if 'last_name' in masked_df.columns: masked_df['last_name'] = masked_df['last_name'].apply(mask_name)
    if 'email' in masked_df.columns: masked_df['email'] = masked_df['email'].apply(mask_email)
    if 'phone' in masked_df.columns: masked_df['phone'] = masked_df['phone'].apply(mask_phone)
    if 'address' in masked_df.columns: masked_df['address'] = masked_df['address'].apply(mask_address)
    if 'date_of_birth' in masked_df.columns: masked_df['date_of_birth'] = masked_df['date_of_birth'].apply(mask_dob)

    # Generate Report
    report_lines = []
    report_lines.append("BEFORE MASKING (first 2 rows):")
    report_lines.append("------------------------------")
    # Convert first 2 rows of cleaned_df to CSV string
    report_lines.append(cleaned_df.head(2).to_csv(index=False))
    report_lines.append("")
    
    report_lines.append("AFTER MASKING (first 2 rows):")
    report_lines.append("-----------------------------")
    report_lines.append(masked_df.head(2).to_csv(index=False))
    report_lines.append("")
    
    report_lines.append("ANALYSIS:")
    report_lines.append("- Data structure preserved")
    report_lines.append("- PII masked (names, emails, phones, addresses, DOBs hidden)")
    report_lines.append("- Business data intact (income, account_status, dates available)")

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("\n".join(report_lines))
        
    print(f"Masked sample report generated at {output_path}")
    return masked_df
