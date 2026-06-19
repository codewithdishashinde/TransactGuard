import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Transactions')

def lambda_handler(event, context):

    response = table.scan()
    items = response['Items']

    total = len(items)

    success = len([
        i for i in items
        if i.get('status') == 'SUCCESS'
    ])

    retry = len([
        i for i in items
        if i.get('status') == 'RETRY'
    ])

    retry_success = len([
        i for i in items
        if i.get('status') == 'SUCCESS_AFTER_RETRY'
    ])

    fraud = len([
        i for i in items
        if i.get('status') == 'FRAUD_REVIEW'
    ])

    return {
        "statusCode": 200,
        "headers": {
            "access-control-allow-origin": "*",
            "access-control-allow-methods": "GET,POST,OPTIONS",
            "access-control-allow-headers": "*",
            "content-type": "application/json"
        },
        "body": json.dumps({
            "total_transactions": total,
            "successful_transactions": success,
            "retried_transactions": retry,
            "successful_after_retry": retry_success,
            "fraud_transactions": fraud
        })
    }