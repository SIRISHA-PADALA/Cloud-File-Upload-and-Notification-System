# Cloud File Upload and Notification System

A cloud-based file upload application built with **Amazon EC2, Flask, Amazon S3, AWS Lambda and Amazon SNS**.

The application provides a web page hosted on an EC2 instance. A user selects a file and uploads it through the Flask backend to an S3 bucket. S3 object-created events can trigger the notification workflow, and an email notification is delivered through SNS.

> **Note:** Add your own AWS Console and application screenshots to `docs/screenshots/` using the filenames listed below. The image sections will display once those images are committed. Never include AWS access keys, secret keys, passwords, account IDs, private email addresses, or other sensitive information in screenshots.

---

## Screenshots

### 1. Application home page

![Application home page](docs/screenshots/01-application-home.png)

*The web interface hosted on the EC2 instance.*

### 2. File selected for upload

![File selected](docs/screenshots/02-file-selected.png)

*Selecting a file before submitting the upload form.*

### 3. Successful file upload

![Successful upload](docs/screenshots/03-upload-success.png)

*The application response after the upload request succeeds.*

### 4. Amazon S3 bucket

![S3 bucket objects](docs/screenshots/04-s3-bucket-objects.png)

*The uploaded object visible in the configured S3 bucket.*

### 5. S3 event notification configuration

![S3 event configuration](docs/screenshots/05-s3-event-notification.png)

*The S3 event notification configuration used to start the notification workflow.*

### 6. AWS Lambda function

![Lambda function](docs/screenshots/06-lambda-function.png)

*The Lambda function configuration and code.*

### 7. Amazon SNS subscription

![SNS subscription](docs/screenshots/07-sns-subscription.png)

*The SNS email subscription showing its confirmation status. Hide personal email addresses.*

### 8. Email notification received

![Email notification](docs/screenshots/08-email-notification.png)

*The notification email received after uploading a file. Hide personal details before sharing.*

### 9. CloudFormation stack

![CloudFormation stack](docs/screenshots/09-cloudformation-stack.png)

*The CloudFormation stack showing its successful deployment status.*

---

## Architecture

```text
User
 |
 | Selects and uploads a file
 v
EC2 Instance
(Flask Web Application)
 |
 | boto3 PutObject
 v
Amazon S3 Bucket
 |
 | Object-created event
 v
AWS Lambda
 |
 | Notification workflow
 v
Amazon SNS
 |
 | Email notification
 v
Subscribed Email Address
```

The exact event wiring and notification behavior depend on the deployed AWS configuration. Confirm the S3 event destination and Lambda code in your AWS account before treating this diagram as a record of the deployed setup.

## AWS Services Used

| Service | Purpose |
|---|---|
| Amazon EC2 | Hosts the Flask web application |
| Flask | Provides the web page and upload endpoint |
| Amazon S3 | Stores uploaded files |
| AWS Lambda | Processes S3 event records, if configured as the event destination |
| Amazon SNS | Sends email notifications to confirmed subscribers |
| AWS CloudFormation | Provisions and manages the AWS infrastructure |
| IAM | Controls permissions between AWS services |

## Repository Structure

```text
Cloud-File-Upload-and-Notification-System/
├── ec2/
│   ├── app.py
│   ├── requirements.txt
│   └── templates/
│       └── index.html
├── lambda/
│   └── notification_formatter.py
├── docs/
│   └── screenshots/
│       ├── 01-application-home.png
│       ├── 02-file-selected.png
│       ├── 03-upload-success.png
│       ├── 04-s3-bucket-objects.png
│       ├── 05-s3-event-notification.png
│       ├── 06-lambda-function.png
│       ├── 07-sns-subscription.png
│       ├── 08-email-notification.png
│       └── 09-cloudformation-stack.png
└── README.md
```

## Application Setup

### Prerequisites

- An AWS account
- An EC2 instance with network access
- An S3 bucket
- An IAM instance role that permits the application to upload objects to the intended bucket
- Python 3 and pip

### 1. Clone the repository

```bash
git clone https://github.com/SIRISHA-PADALA/Cloud-File-Upload-and-Notification-System.git
cd Cloud-File-Upload-and-Notification-System
```

### 2. Install dependencies

```bash
cd ec2
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure environment variables

Set the bucket name and AWS Region used by your application:

```bash
export S3_BUCKET="your-s3-bucket-name"
export AWS_REGION="us-east-1"
```

Use an EC2 IAM instance role for AWS permissions. Do not put access keys in the source code or commit them to GitHub.

### 4. Run the application

```bash
python app.py
```

For a production deployment, run Flask behind a production WSGI server and configure a web server and HTTPS as appropriate. Do not expose Flask's development server directly to the public internet.

## Upload and Notification Workflow

1. The user opens the application in a browser.
2. The user selects a file and submits the form.
3. The Flask backend receives the file.
4. The backend uses the AWS SDK for Python (boto3) to upload the file to S3.
5. An S3 object-created event can invoke the configured Lambda function.
6. The notification workflow publishes to SNS, and SNS sends an email to confirmed subscribers.

**Implementation note:** The repository's `lambda/notification_formatter.py` is a basic event-record logging example. It does not itself publish an SNS message. If your deployed environment uses Lambda to publish to SNS, update this sample with the actual implementation and required environment variables and IAM permissions before describing it as the deployed notification code.

## Security Notes

- Keep S3 Block Public Access enabled unless public access is explicitly required.
- Grant the EC2 instance role only the S3 permissions it needs.
- Grant Lambda only the permissions required for its event processing and SNS publishing.
- Do not commit credentials, private keys, .env files, or sensitive screenshots.
- Restrict SSH access to trusted IP addresses; do not use `0.0.0.0/0` for SSH.
- Validate uploaded file names, sizes and types in a production application.
- Use HTTPS for a public-facing deployment.

## Future Improvements

- Add upload size and file-type validation.
- Display upload progress and clearer error messages.
- Add structured application logging and monitoring.
- Add automated tests.
- Add a production deployment configuration and HTTPS.

## Author

**Sirisha Padala**

GitHub: [SIRISHA-PADALA](https://github.com/SIRISHA-PADALA)

## License

Add a license file if you intend to specify reuse and distribution terms for this project.
