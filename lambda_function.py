import json
import boto3
import uuid

s3 = boto3.client('s3')
BUCKET_NAME = "text-summarizer-jai-2024"  # we'll create this next

def summarize_text(text):
    sentences = text.split('.')
    return '.'.join(sentences[:2]).strip()

def lambda_handler(event, context):
    try:
        # Parse input from API Gateway
        body = json.loads(event['body'])
        input_text = body.get('text', '')

        if not input_text:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'No text provided'})
            }

        # Summarize text
        summary = summarize_text(input_text)

        # Generate unique file name
        file_name = f"{uuid.uuid4()}.txt"

        # Upload to S3
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=file_name,
            Body=summary
        )

        return {
            'statusCode': 200,
            'body': json.dumps({
                'summary': summary,
                'file': file_name
            })
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }