def lambda_handler(event, context):
    """
    Handle S3 ObjectCreated notifications delivered to this Lambda function.
    The S3 event is logged so it can be inspected in CloudWatch Logs.
    """
    records = event.get("Records", [])

    for record in records:
        s3_info = record.get("s3", {})
        bucket = s3_info.get("bucket", {}).get("name", "unknown")
        object_key = s3_info.get("object", {}).get("key", "unknown")

        print(f"New file uploaded: s3://{bucket}/{object_key}")

    return {
        "statusCode": 200,
        "body": f"Processed {len(records)} S3 event record(s)."
    }
