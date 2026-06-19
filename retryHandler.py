import json
import boto3
import uuid
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Transactions')

def lambda_handler(event, context):

    for record in event['Records']:

        body = json.loads(record['body'])

        table.put_item(
            Item={
                'transaction_id': str(uuid.uuid4()),
                'idempotency_key': body['idempotency_key'],
                'amount': body['amount'],
                'status': 'SUCCESS_AFTER_RETRY',
                'timestamp': str(datetime.now())
            }
        )

    return {
        'statusCode': 200
    }