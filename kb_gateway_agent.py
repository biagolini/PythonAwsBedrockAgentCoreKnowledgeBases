"""
Query a Bedrock Managed Knowledge Base through AgentCore Gateway.

This script demonstrates how to connect to a Knowledge Base exposed
through AgentCore Gateway using the Strands Agents SDK and MCP protocol.
The agent discovers the retrieval tools automatically and uses them
to answer questions grounded in your private data.
"""

import os
import sys
import logging
import warnings
from dotenv import load_dotenv

logging.getLogger("asyncio").setLevel(logging.CRITICAL)
warnings.filterwarnings("ignore", category=DeprecationWarning)

load_dotenv()

region = os.getenv("AWS_REGION", "us-east-1")
gateway_id = os.getenv("GATEWAY_ID")

if not gateway_id:
    print("Error: GATEWAY_ID not set in .env file")
    sys.exit(1)

gateway_url = f"https://{gateway_id}.gateway.bedrock-agentcore.{region}.amazonaws.com/mcp"

print(f"Connecting to Gateway: {gateway_url}\n")

from strands import Agent
from strands.models.bedrock import BedrockModel
from strands.tools.mcp import MCPClient
from mcp_proxy_for_aws.client import aws_iam_streamablehttp_client

mcp_client = MCPClient(lambda: aws_iam_streamablehttp_client(
    endpoint=gateway_url,
    aws_region=region,
    aws_service="bedrock-agentcore",
))

model = BedrockModel(
    model_id="us.amazon.nova-pro-v1:0",
    region_name=region,
)

system_prompt = (
    "You are a helpful sales assistant for a used car dealership. "
    "Use the knowledge base tools to find information about vehicles, "
    "maintenance, and financing. Always cite your sources."
)

prompt = "What are the main differences between SUVs and sedans for families? What do you recommend for a budget of $25,000?"

print(f"Prompt: {prompt}\n")

try:
    with mcp_client:
        tools = mcp_client.list_tools_sync()
        print(f"Discovered tools: {[t.tool_name for t in tools]}\n")
        agent = Agent(model=model, tools=tools, system_prompt=system_prompt)
        response = agent(prompt)
        print("\n--- Agent Response ---")
        print(response.message["content"][0]["text"])
except Exception as e:
    print(f"\nError: {e}")
finally:
    print("\nDone.")
    sys.stdout.flush()
    os._exit(0)
