import json
import boto3

def lambda_handler(event, context):

    detail = event.get("detail", {})

    # Time handling (safe for all EventBridge events)
    event_time = detail.get("eventTime") or event.get("time")

    event_name = detail.get("eventName")
    event_source = detail.get("eventSource")

    user_name = detail.get("userIdentity", {}).get("userName", "unknown")

    # Resource name depends on service
    resource_name = None

    if event.get("source") == "aws.s3":
        resource_name = detail.get("requestParameters", {}).get("bucketName")

    elif event.get("source") == "aws.ec2":
        resource_name = detail.get("instance-id")

    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table("prac-devops-dynamo-db")

    table.put_item(
        Item={
            "eventTime": event_time,
            "eventName": event_name,
            "eventSource": event_source,
            "userName": user_name,
            "resourceName": resource_name
        }
    )

    return {
        "statusCode": 200,
        "body": json.dumps("Event stored successfully")
    }
