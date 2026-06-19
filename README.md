# 🚀 TransactGuard

## Cloud-Native Payment Processing & Fraud Detection System

TransactGuard is a cloud-native payment processing and fraud detection system built using AWS serverless technologies. The project demonstrates event-driven architecture, automatic retry handling, transaction monitoring, and real-time analytics using AWS Lambda, API Gateway, DynamoDB, SQS, CloudWatch, and S3.

### AWS Services Used

- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon SQS
- Amazon CloudWatch
- Amazon S3

---

## Architecture

### System Flow

User
↓
API Gateway
↓
Lambda (processPayment)
↓
DynamoDB

Failed Payments
↓
SQS Retry Queue
↓
Lambda (retryHandler)
↓
DynamoDB

Dashboard
↓
S3 Static Website
↓
API Gateway
↓
Lambda (getStats)
↓
DynamoDB

![Architecture](architecture%20diagram.jpeg)

---

## Features

✅ Payment Processing

✅ Fraud Detection

✅ Automatic Retry Handling

✅ Real-Time Dashboard

✅ Cloud Monitoring

---

## Project Components

### Lambda Functions

- processPayment.py
- retryHandler.py
- getStats.py

### Dashboard

- index.html
- Chart.js

### Database

- DynamoDB Transactions Table

### Queue

- PaymentRetryQueue
- PaymentDLQ

---

## Screenshots

### Dashboard

![Dashboard](Dashboard.jpeg)

### Lambda Functions

![Functions](functions.jpeg)

### API Routes

![Routes](routes.jpeg)

### DynamoDB

![DynamoDB](dynamoDB.jpeg)

### SQS Queues

![Queues](Queues.jpeg)

### CloudWatch Logs

![CloudWatch](cloudwatch logs.jpeg)

## Skills Demonstrated

- Serverless Architecture
- Cloud Computing
- AWS Lambda
- API Gateway
- DynamoDB
- Amazon SQS
- CloudWatch Monitoring
- Event-Driven Systems
- Fault Tolerance
- Dashboard Development

---

## Author

**Disha Shinde**

Cloud & DevOps Enthusiast
