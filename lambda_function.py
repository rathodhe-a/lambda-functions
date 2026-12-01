import boto3
import os
import tempfile
from PIL import Image
from datetime import datetime

s3 = boto3.client('s3')
sns = boto3.client('sns')

PROCESSED_BUCKET = "project01-processeddata"

SNS_TOPIC_ARN = "arn:aws:sns:us-east-1:376066711370:ImageProcessingNotification"


def lambda_handler(event, context):

    source_bucket = event['Records'][0]['s3']['bucket']['name']

    source_key = event['Records'][0]['s3']['object']['key']

    temp_input = os.path.join(
        tempfile.gettempdir(),
        source_key
    )

    temp_output = os.path.join(
        tempfile.gettempdir(),
        f"compressed_{source_key}"
    )
    print(event)

    print("Bucket:", source_bucket)
    print("Object:", source_key)
    print(
        f"Processing {source_key}"
    )
    print("Downloading file...")
    s3.download_file(
        source_bucket,
        source_key,
        temp_input
    )
    print("File downloaded")

    print("Opening image")

    img = Image.open(temp_input)
    print("Resizing image")

    img.save(
        temp_output,
        optimize=True,
        quality=60
    )
    print("Saving image")

    timestamp = datetime.now().strftime(
        "%Y%m%d%H%M%S"
    )

    new_filename = (
        f"compressed_{timestamp}_{source_key}"
    )

    print("Uploading image")

    s3.upload_file(
        temp_output,
        PROCESSED_BUCKET,
        new_filename
    )

    print("Upload completed")

    sns.publish(
        TopicArn="arn:aws:sns:us-east-1:376066711370:ImageProcessingNotification",
        Subject="Image Processing Completed",
        Message=f"""
    
    print("SNS email notification is sent.")
Input File: {source_key}

Output File:
{new_filename}

Bucket:
{PROCESSED_BUCKET}

Status:
SUCCESS
"""
    )

    return {
        "statusCode": 200,
        "body": "File processed successfully"
    }
