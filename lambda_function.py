import json
import boto3

s3 = boto3.client('s3')

def predict_sentiment(text):
    positive_words = ["good", "great", "amazing", "love", "excellent"]
    negative_words = ["bad", "terrible", "worst", "hate", "awful"]

    text = text.lower()

    pos_score = sum(word in text for word in positive_words)
    neg_score = sum(word in text for word in negative_words)

    if pos_score > neg_score:
        return "Positive", 0.8
    else:
        return "Negative", 0.8


def lambda_handler(event, context):
    try:
        bucket = event['Records'][0]['s3']['bucket']['name']
        key = event['Records'][0]['s3']['object']['key']

        file = s3.get_object(Bucket=bucket, Key=key)
        text = file['Body'].read().decode('utf-8')

        sentiment, confidence = predict_sentiment(text)

        result = {
            "sentiment": sentiment,
            "confidence": confidence
        }

        s3.put_object(
            Bucket=bucket,
            Key="output/result.json",
            Body=json.dumps(result)
        )

        return {"statusCode": 200}

    except Exception as e:
        return {"statusCode": 500, "body": str(e)}