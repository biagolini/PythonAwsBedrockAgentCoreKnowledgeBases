"""
Retrieve relevant passages from a Bedrock Managed Knowledge Base.

This script demonstrates how to query a knowledge base using the
Bedrock Agent Runtime API and retrieve passages with source citations.
"""

import os
import boto3
from dotenv import load_dotenv

load_dotenv()

region = os.getenv("AWS_REGION", "us-east-1")
kb_id = os.getenv("KNOWLEDGE_BASE_ID")

if not kb_id:
    raise ValueError("KNOWLEDGE_BASE_ID not set in .env file")

client = boto3.client("bedrock-agent-runtime", region_name=region)

query = "What SUVs are good for families with a budget under $25,000?"

print(f"Query: {query}\n")

response = client.retrieve(
    knowledgeBaseId=kb_id,
    retrievalQuery={"text": query},
    retrievalConfiguration={
        "managedSearchConfiguration": {
            "numberOfResults": 3
        }
    }
)

print("--- Retrieved Passages ---\n")
for i, result in enumerate(response["retrievalResults"], 1):
    content = result["content"]["text"]
    source = result.get("location", {}).get("s3Location", {}).get("uri", "Unknown")
    score = result.get("score", 0)
    print(f"Result {i} (score: {score:.4f}):")
    print(f"  Source: {source}")
    print(f"  Content: {content[:200]}...")
    print()
