# AWS Cloud Computing Lab Project Setup Guide

This project is configured to work with 4 core AWS services. Follow these steps to set up your environment for the lab demonstration.

## 1. Amazon RDS (Relational Database Service)
The project uses PostgreSQL.
- **Create**: Create a PostgreSQL instance in RDS (Free Tier).
- **Security**: Update the security group to allow inbound traffic from your EC2 instance (or your IP) on port `5432`.
- **.env**: Update the following in your `.env` file:
  ```env
  DB_NAME=your_db_name
  DB_USER=your_db_user
  DB_PASSWORD=your_db_pass
  DB_HOST=your_rds_endpoint.amazonaws.com
  DB_PORT=5432
  ```

## 2. Amazon S3 (Simple Storage Service)
Used for storing and serving PDF invoices.
- **Create Bucket**: Create a bucket (e.g., `foody-invoices`).
- **Permissions**: Disable "Block all public access" if you want users to view PDFs via direct links.
- **.env**: Update the following:
  ```env
  AWS_STORAGE_BUCKET_NAME=your_bucket_name
  AWS_S3_REGION_NAME=your_region (e.g., us-east-1)
  ```

## 3. Amazon SES (Simple Email Service)
Used for sending invoice notifications.
- **Identity**: Verify your sender email address in the SES "Identities" section.
- **Sandbox**: If you are in Sandbox mode, you also need to verify the recipient email addresses.
- **.env**: Update the following:
  ```env
  USE_AWS_SES=True
  DEFAULT_FROM_EMAIL=Your Verified Email <your@email.com>
  ```

## 4. Amazon EC2 (Elastic Compute Cloud)
Used to host this Django application.
- **Launch**: Launch a Linux instance (e.g., Ubuntu 22.04).
- **Security**: Open ports `80` (HTTP) and `8000` (Django default) in the security group.
- **IAM**: Create an IAM User with `AmazonS3FullAccess` and `AmazonSESFullAccess` and add the keys to your `.env`:
  ```env
  AWS_ACCESS_KEY_ID=your_access_key
  AWS_SECRET_ACCESS_KEY=your_secret_key
  ```

---

## 🛠️ Running the Project
Once the AWS services are ready:
1. Activate environment: `.venv\Scripts\activate` (or `source .venv/bin/activate`)
2. Run migrations: `python manage.py migrate`
3. Start server: `python manage.py runserver`

When you complete a payment, the app will automatically:
1. Generate a PDF.
2. Upload it to **S3**.
3. Send an email via **SES**.
4. Log the record in **RDS**.
