# AWS Bedrock AgentCore Knowledge Bases

**Author:** Carlos Biagolini-Jr.

**LinkedIn:** [https://www.linkedin.com/in/biagolini/](https://www.linkedin.com/in/biagolini/)

**Medium:** [https://medium.com/@biagolini](https://medium.com/@biagolini)

## Overview

This project demonstrates how to use [Amazon Bedrock Managed Knowledge Bases](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html) with [AgentCore Gateway](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-target-connector-managed-kb.html) to enable AI agents to perform RAG (Retrieval-Augmented Generation) over private documents stored in S3.

The scripts show how to query a managed knowledge base directly using the Bedrock Agent Runtime API, and how to access it through AgentCore Gateway using the Strands Agents SDK.

## Prerequisites

- AWS account with credentials configured
- Python 3.12 installed
- IAM user or role with permissions to use Amazon Bedrock AgentCore and Bedrock Knowledge Bases
- AWS Region where AgentCore is available (us-east-1, us-west-2, ap-southeast-2, or eu-central-1)
- A Bedrock Managed Knowledge Base already created (see the companion article for step-by-step instructions)

## Setup

1. Clone this repository:

```bash
git clone https://github.com/biagolini/PythonAwsBedrockAgentCoreKnowledgeBases.git
cd PythonAwsBedrockAgentCoreKnowledgeBases
```

2. Create and activate a virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Copy the example environment file and edit with your values:

```bash
cp .env.example .env
```

## Sample Documents

The `demos/` directory contains sample markdown files about cars (SUV vs Sedan comparison, maintenance tips, financing guide). Upload these files to your S3 bucket and use them as the data source for the managed knowledge base. Markdown format is used to enable future exploration of advanced chunking strategies.

## Usage

### Step 1: Query the Knowledge Base Directly

```bash
python kb_retrieve.py
```

This script queries the knowledge base using the Bedrock Agent Runtime `retrieve` API and returns relevant passages with source citations and confidence scores.

### Step 2: Query via AgentCore Gateway

```bash
python kb_gateway_agent.py
```

This script connects to the knowledge base through AgentCore Gateway using the Strands Agents SDK and MCP protocol. The agent discovers the retrieval tools automatically and uses them to answer questions grounded in your private data.

## Project Structure

```
.
├── .env.example              # Template for environment variables
├── .gitignore
├── requirements.txt          # Python dependencies
├── kb_retrieve.py            # Direct KB query using Bedrock Agent Runtime API
├── kb_gateway_agent.py       # KB query via AgentCore Gateway + Strands SDK
├── demos/                    # Sample documents to upload to S3
│   ├── suv-vs-sedan-guide.md
│   ├── car-maintenance-tips.md
│   ├── financing-guide.md
│   └── powertrain-comparison-guide.md
├── LICENSE
└── README.md
```

## Cleanup

After testing, delete the resources:

- Delete the Gateway and its targets
- Delete the Managed Knowledge Base
- Empty and delete the S3 bucket
- Delete the IAM roles created for the Gateway

## Contributing

Feel free to submit issues and pull requests.

## License

This project is open source and available under the [MIT License](LICENSE).
