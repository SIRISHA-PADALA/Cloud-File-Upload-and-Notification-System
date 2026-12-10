import os
from flask import Flask, render_template, request
import boto3
from botocore.exceptions import BotoCoreError, ClientError

app = Flask(__name__)

S3_BUCKET = os.environ.get("S3_BUCKET")
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")

s3 = boto3.client("s3", region_name=AWS_REGION)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_file():
    if not S3_BUCKET:
        return "S3_BUCKET environment variable is not configured.", 500

    uploaded_file = request.files.get("file")
    if uploaded_file is None or uploaded_file.filename == "":
        return "Please choose a file.", 400

    try:
        s3.upload_fileobj(
            uploaded_file,
            S3_BUCKET,
            uploaded_file.filename
        )
        return f"File '{uploaded_file.filename}' uploaded successfully."
    except (BotoCoreError, ClientError):
        app.logger.exception("S3 upload failed")
        return "Upload failed. Please check the server logs.", 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
