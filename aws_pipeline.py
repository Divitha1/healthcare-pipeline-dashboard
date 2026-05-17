import boto3
import os
from botocore.exceptions import NoCredentialsError, ClientError
from dotenv import load_dotenv

# Load keys from .env file
load_dotenv()
AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY")
AWS_SECRET_KEY = os.getenv("AWS_SECRET_KEY")
BUCKET_NAME    = "healthcare-pipeline-divitha"
REGION         = "ap-south-1"

def upload_to_s3(local_file, s3_filename):
    """Upload a single file to S3 bucket."""
    
    s3 = boto3.client(
        's3',
        aws_access_key_id     = AWS_ACCESS_KEY,
        aws_secret_access_key = AWS_SECRET_KEY,
        region_name           = REGION
    )
    
    try:
        s3.upload_file(local_file, BUCKET_NAME, s3_filename)
        print(f"  [+] Uploaded : {s3_filename} ✓")
        return True
    except FileNotFoundError:
        print(f"  [!] File not found : {local_file}")
        return False
    except NoCredentialsError:
        print("  [!] Invalid AWS credentials")
        return False
    except ClientError as e:
        print(f"  [!] AWS Error : {e}")
        return False

def run_aws_pipeline():
    
    print("=" * 45)
    print("     AWS PIPELINE REPORT - STEP 5")
    print("=" * 45)
    
    # ── Files to upload ────────────────────────────────
    files_to_upload = [
        # (local path,                          s3 folder/filename)
        ("data/healthcare_dataset.csv",         "raw/healthcare_dataset.csv"),
        ("data/cleaned_healthcare_data.csv",    "cleaned/cleaned_healthcare_data.csv"),
        ("data/featured_healthcare_data.csv",   "featured/featured_healthcare_data.csv"),
        ("data/queries.sql",                    "sql/queries.sql"),
    ]
    
    print(f"\n  Bucket : {BUCKET_NAME}")
    print(f"  Region : {REGION}")
    print(f"\n  Uploading {len(files_to_upload)} files...\n")
    
    # ── Upload each file ───────────────────────────────
    success_count = 0
    for local_file, s3_file in files_to_upload:
        result = upload_to_s3(local_file, s3_file)
        if result:
            success_count += 1
    
    # ── Final report ───────────────────────────────────
    print(f"\n  Successfully uploaded : {success_count}/{len(files_to_upload)} files")
    
    if success_count == len(files_to_upload):
        print("\n[SUCCESS] All files uploaded to AWS S3!")
    else:
        print("\n[WARNING] Some files failed to upload")
    
    print("=" * 45)

# Run AWS pipeline
run_aws_pipeline()