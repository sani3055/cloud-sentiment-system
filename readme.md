# Event-Driven Sentiment Analysis System (AWS)

## Overview
This project implements a serverless sentiment analysis system using AWS Lambda and S3.

## Architecture
S3 (input) → Lambda → S3 (output)

## Features
- Event-driven processing
- Serverless architecture
- Automatic execution on file upload
- CloudWatch monitoring

## How it works
1. Upload text file to S3 input folder
2. Lambda is triggered automatically
3. Sentiment is computed
4. Result is stored in S3 output folder

## Tech Stack
- AWS Lambda
- Amazon S3
- Python