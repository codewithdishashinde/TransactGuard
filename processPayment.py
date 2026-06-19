import json
import boto3
import uuid
import random
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Transactions')

sqs = boto3.client('sqs')

QUEUE_URL = "https://sqs.ap-south-1.amazonaws.com/677276110086/PaymentRetryQueue"

def lambda_handler(event, context):

    body = json.loads(event['body'])

    amount = int(body['amount'])
    idempotency_key = body['idempotency_key']

    response = table.scan()

    for item in response.get('Items', []):

        if item.get('idempotency_key') == idempotency_key:

            return {
                'statusCode': 409,
                'body': json.dumps({
                    'message': 'Duplicate Transaction'
                })
            }

    transaction_id = str(uuid.uuid4())

    # Fraud Detection
    if amount > 10000:

        status = "FRAUD_REVIEW"

    # Random Failure Simulation
    elif random.randint(1, 10) <= 2:

        sqs.send_message(
            QueueUrl=QUEUE_URL,
            MessageBody=json.dumps(body)
        )

        status = "RETRY"

    # Normal Success
    else:

        status = "SUCCESS"

    table.put_item(
        Item={
            'transaction_id': transaction_id,
            'idempotency_key': idempotency_key,
            'amount': amount,
            'status': status,
            'timestamp': str(datetime.now())
        }
    )

    return {
        'statusCode': 200,
        'body': json.dumps({
            'transaction_id': transaction_id,
            'status': status
        })
    }