# 🚀 Serverless Text Summarizer API

## 📌 Overview

A serverless REST API that summarizes input text using AWS Lambda and stores results in Amazon S3.

## 🛠️ Tech Stack

* AWS Lambda (Python)
* API Gateway (HTTP API)
* Amazon S3
* AWS CLI

## ⚙️ Architecture

Client → API Gateway → Lambda → S3 → Response

## 🔥 Features

* Accepts text via REST API
* Generates summary (first 2 sentences)
* Stores summary in S3
* Returns summary + file name

## 🧪 API Endpoint

POST /summarize

### Request

```json
{
  "text": "Your input text here"
}
```

### Response

```json
{
  "summary": "Shortened text",
  "file": "file-id.txt"
}
```

## 💡 Why Serverless?

* No server management
* Auto scaling
* Cost efficient (Free Tier)

## 🚀 Future Improvements

* AI-based summarization (NLP)
* Add authentication
* Add frontend UI
