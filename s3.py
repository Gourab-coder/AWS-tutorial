import os
import boto3
from dotenv import load_dotenv

load_dotenv()

# Load s3 client
s3_client = boto3.client(
    's3',
    region_name=os.getenv('AWS_DEFAULT_REGION'),
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY')
)

# Test AWS S3 connection
response = s3_client.list_buckets()

print("AWS S3 connected successfully!")

for bucket in response['Buckets']:
    print(f"Bucket name: {bucket['Name']}")
    print(f"Creation Date: {bucket['CreationDate']}")