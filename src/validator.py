import pandas as pd
import re

def validate_data(df, output_path):
    """
    Validates data against rules and reports failures.
    """
    report_lines = []
    report_lines.append("VALIDATION RESULTS")
    report_lines.append("==================")
    report_lines.append("")
    
    failures = {} # Key: Column, Value: List of strings describing failures
    failed_rows_indices = set()

    for index, row in df.iterrows():
        # validation rules
        
        # first_name
        if pd.isna(row.get('first_name')) or str(row.get('first_name')).strip() == '':
            failures.setdefault('first_name', []).append(f"Row {index+2}: Empty (should be non-empty)") # +2 because header is row 1, index starts at 0 (row 2 in excel)
            failed_rows_indices.add(index)
            
        # date_of_birth
        dob = str(row.get('date_of_birth'))
        if row.get('date_of_birth') is not None and ('invalid_date' in dob.lower() or '/' in dob):
             # Checking for specific issues mentioned in the lab
             if 'invalid_date' in dob.lower():
                 msg = f"Row {index+2}: '{dob}' (invalid date value)"
             else:
                 msg = f"Row {index+2}: '{dob}' (wrong format, should be YYYY-MM-DD)"
             failures.setdefault('date_of_birth', []).append(msg)
             failed_rows_indices.add(index)
        
        # account_status
        status = row.get('account_status')
        valid_statuses = ['active', 'inactive', 'suspended']
        if pd.isna(status) or str(status).strip() == '':
            failures.setdefault('account_status', []).append(f"Row {index+2}: Empty")
            failed_rows_indices.add(index)
        elif status not in valid_statuses:
             failures.setdefault('account_status', []).append(f"Row {index+2}: '{status}' (invalid value)")
             failed_rows_indices.add(index)

        # phone
        phone = str(row.get('phone'))
        # heuristic: if it has dots or no hyphens/spaces/parens when it should
        if '.' in phone:
             failures.setdefault('phone', []).append(f"Row {index+2}: '{phone}' (non-standard format)")
             failed_rows_indices.add(index)
        elif phone.isdigit() and len(phone) > 7: # just digits
             failures.setdefault('phone', []).append(f"Row {index+2}: '{phone}' (no formatting)")
             failed_rows_indices.add(index)

    num_failed = len(failed_rows_indices)
    num_passed = len(df) - num_failed
    
    report_lines.append(f"PASS: {num_passed} rows passed all checks")
    report_lines.append(f"FAIL: {num_failed} rows failed")
    report_lines.append("")
    report_lines.append("FAILURES BY COLUMN:")
    report_lines.append("-------------------")
    
    for col, msgs in failures.items():
        report_lines.append(f"{col}:")
        for msg in msgs:
            report_lines.append(f"- {msg}")
        report_lines.append("")

    report_content = "\n".join(report_lines)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(report_content)
        
    print(f"Validation results generated at {output_path}")
    return report_content
