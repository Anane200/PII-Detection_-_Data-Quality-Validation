import os
import pandas as pd
from src.data_loader import load_data
from src.data_quality_analyzer import analyze_quality
from src.pii_detector import detect_pii
from src.validator import validate_data
from src.data_cleaner import clean_data
from src.masker import mask_data

def main():
    # Setup paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(base_dir, 'customers_raw.csv')
    output_dir = os.path.join(base_dir, 'outputs')
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    report_path = os.path.join(output_dir, 'pipeline_execution_report.txt')
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("PIPELINE EXECUTION REPORT\n")
        f.write("=========================\n")
        f.write(f"Timestamp: {pd.Timestamp.now()}\n\n")

    def log_stage(stage_name, message):
        print(f"[{stage_name}] {message}")
        with open(report_path, 'a', encoding='utf-8') as f:
            f.write(f"Stage: {stage_name}\n")
            f.write(f"{message}\n\n")

    # 1. Load Data
    log_stage("LOAD", "Loading data...")
    df = load_data(input_file)
    if df is None:
        log_stage("LOAD", "Failed to load data. Exiting.")
        return
    log_stage("LOAD", f"✓ Loaded customers_raw.csv\n- {df.shape[0]} rows, {df.shape[1]} columns")

    # 2. Analyze Quality (Exploratory)
    log_stage("ANALYZE", "Running exploratory data quality analysis...")
    analyze_quality(df, os.path.join(output_dir, 'data_quality_report.txt'))
    log_stage("ANALYZE", "✓ Generated data_quality_report.txt")

    # 3. Detect PII
    log_stage("DETECT PII", "Detecting PII...")
    detect_pii(df, os.path.join(output_dir, 'pii_detection_report.txt'))
    log_stage("DETECT PII", "✓ Generated pii_detection_report.txt")

    # 4. Validate (Pre-cleaning)
    log_stage("VALIDATE (Raw)", "Validating raw data...")
    validate_data(df, os.path.join(output_dir, 'validation_results_raw.txt'))
    log_stage("VALIDATE (Raw)", "✓ Generated validation_results_raw.txt")

    # 5. Clean Data
    log_stage("CLEAN", "Cleaning data...")
    cleaned_df = clean_data(df, os.path.join(output_dir, 'cleaning_log.txt'))
    cleaned_csv_path = os.path.join(output_dir, 'customers_cleaned.csv')
    cleaned_df.to_csv(cleaned_csv_path, index=False)
    log_stage("CLEAN", f"✓ Data cleaned and saved to {cleaned_csv_path}")

    # 6. Validate (Post-cleaning)
    log_stage("VALIDATE (Cleaned)", "Validating cleaned data...")
    validate_data(cleaned_df, os.path.join(output_dir, 'validation_results_cleaned.txt'))
    log_stage("VALIDATE (Cleaned)", "✓ Generated validation_results_cleaned.txt")

    # 7. Mask PII
    log_stage("MASK", "Masking PII...")
    masked_df = mask_data(df, cleaned_df, os.path.join(output_dir, 'masked_sample.txt'))
    masked_csv_path = os.path.join(output_dir, 'customers_masked.csv')
    masked_df.to_csv(masked_csv_path, index=False)
    log_stage("MASK", f"✓ Data masked and saved to {masked_csv_path}")

    log_stage("SUMMARY", "Pipeline execution completed successfully.")

if __name__ == "__main__":
    main()
