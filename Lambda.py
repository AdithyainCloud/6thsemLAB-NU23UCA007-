import json
import boto3

table = boto3.resource('dynamodb').Table('students')

def lambda_handler(event, context):
    method = event['httpMethod']
    body = json.loads(event.get('body') or '{}')
    reg = (event.get('queryStringParameters') or {}).get('regNo')

    if method == 'POST':
        table.put_item(Item={'regNo': body['regNo'], 'name': body['name']})
        return out(200, 'Created!')

    if method == 'GET':
        item = table.get_item(Key={'regNo': reg}).get('Item')
        return out(200, item) if item else out(404, 'Not found')

    if method == 'PUT':
        table.update_item(
            Key={'regNo': body['regNo']},
            UpdateExpression='SET #n = :n',
            ExpressionAttributeNames={'#n': 'name'},
            ExpressionAttributeValues={':n': body['name']}
        )
        return out(200, 'Updated!')

    if method == 'DELETE':
        table.delete_item(Key={'regNo': reg})
        return out(200, 'Deleted!')

def out(status, data):
    return {
        'statusCode': status,
        'headers': {'Access-Control-Allow-Origin': '*'},
        'body': json.dumps(data)
    }