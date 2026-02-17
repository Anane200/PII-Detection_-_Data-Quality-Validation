import pandas as pd
import numpy as np
import re

def clean_data(df, log_path):
    """
    Cleans the data: normalizes formats, handles missing values.
    Generates a cleaning log.
    Returns: Cleaned DataFrame
    """
    cleaned_df = df.copy()
    log_lines = []
    log_lines.append("DATA CLEANING LOG")
    log_lines.append("=================")
    log_lines.append("")
    log_lines.append("ACTIONS TAKEN:")
    log_lines.append("--------------")
    log_lines.append("Normalization:")

    # 1. Phone Normalization
    def normalize_phone(phone):
        if pd.isna(phone): return phone
        digits = re.sub(r'\D', '', str(phone))
        if len(digits) == 10:
            return f"{digits[:3]}-{digits[3:6]}-{digits[6:]}"
        return phone # return original if not 10 digits
    
    # Count changes
    original_phones = df['phone'].astype(str)
    cleaned_phones = df['phone'].apply(normalize_phone)
    changes = (original_phones != cleaned_phones.astype(str)).sum()
    cleaned_df['phone'] = cleaned_phones
    log_lines.append(f"- Phone format: Converted formats -> XXX-XXX-XXXX ({changes} rows affected)")

    # 2. Date Normalization (date_of_birth)
    # Handle 'invalid_date' and formats like YYYY/MM/DD or MM/DD/YYYY
    def normalize_date(date_str):
        if pd.isna(date_str) or str(date_str).lower() == 'invalid_date':
            return None
        try:
             # flexible parsing
             dt = pd.to_datetime(date_str, errors='coerce')
             if pd.notna(dt):
                 return dt.strftime('%Y-%m-%d')
             return None
        except:
             return None

    original_dob = df['date_of_birth'].astype(str)
    cleaned_dob = df['date_of_birth'].apply(normalize_date)
    # Count naive changes (ignoring NaN to None mapping for a moment, just distinct values)
    # Actually let's just say we standardized them.
    # We can count rows where value changed.
    changes_dob = 0
    for i in range(len(df)):
        if str(df.loc[i, 'date_of_birth']) != str(cleaned_dob[i]):
             changes_dob += 1
    cleaned_df['date_of_birth'] = cleaned_dob
    log_lines.append(f"- Date format: Converted formats -> YYYY-MM-DD ({changes_dob} rows affected)")

    # 3. Name Normalization (Title Case)
    def title_case(name):
        if pd.isna(name): return name
        return str(name).title()
    
    names_changed = 0
    for col in ['first_name', 'last_name']:
         original = df[col]
         cleaned = df[col].apply(title_case)
         # count changes
         for i in range(len(df)):
             if str(df.loc[i, col]) != str(cleaned[i]):
                 names_changed += 1
         cleaned_df[col] = cleaned
    log_lines.append(f"- Name case: Applied title case ({names_changed} rows affected)")

    log_lines.append("")
    log_lines.append("Missing Values:")
    
    # 4. Handle Missing Values
    # Fill Logic:
    # first_name, last_name, address -> '[UNKNOWN]'
    # income -> 0 (or median, but 0 is safer for now)
    # account_status -> 'unknown'
    
    fill_values = {
        'first_name': '[UNKNOWN]',
        'last_name': '[UNKNOWN]',
        'address': '[UNKNOWN]',
        'income': 0,
        'account_status': 'unknown'
    }
    
    for col, fill_val in fill_values.items():
        if col in cleaned_df.columns:
            missing_count = cleaned_df[col].isnull().sum()
            cleaned_df[col] = cleaned_df[col].fillna(fill_val)
            if missing_count > 0:
                log_lines.append(f"- {col}: {missing_count} rows missing -> filled with '{fill_val}'")

    log_lines.append("")
    log_lines.append(f"Output: customers_cleaned.csv ({cleaned_df.shape[0]} rows, {cleaned_df.shape[1]} columns)")

    with open(log_path, 'w', encoding='utf-8') as f:
        f.write("\n".join(log_lines))
        
    print(f"Cleaning log generated at {log_path}")
    return cleaned_df
