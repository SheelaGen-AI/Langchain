# Langchain
# LangChain OpenAI Chat Application with LangSmith Tracing

## Overview

This project demonstrates how to use the LangChain framework to interact with an OpenAI chat model while enabling LangSmith tracing for observability and monitoring.

The application:

* Uses LangChain to communicate with an OpenAI chat model.
* Sends a user prompt to the model.
* Prints the model response in the terminal.
* Enables LangSmith tracing for run tracking.
* Reads all API keys and configuration values from a `.env` file.
* Keeps all application logic in a single file (`main.py`).

---

## Project Structure

```text
langchain-app/
│
├── main.py
├── .env
├── requirements.txt
└── README.md
```

---

## Prerequisites

Before running the application, ensure you have:

* Python 3.9 or higher
* OpenAI API Key
* LangSmith API Key
* Internet connection

---

## Installation

### 1. Clone or Download the Project

```bash
git clone <repository-url>
cd langchain-app
```

### 2. Create a Virtual Environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Configuration

Create a `.env` file in the project root directory.

```env
OPENAI_API_KEY=your_openai_api_key

LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=langchain-assignment
```

### Important Notes

* Never hard-code API keys in source code.
* Never commit `.env` files to source control.
* Store all secrets securely.

---

## Running the Application

Execute the application using:

```bash
python main.py
```

Example Output:

```text
===== MODEL RESPONSE =====

LangChain is a framework that helps developers build applications powered by large language models.
It simplifies prompt management, tool integration, and workflow orchestration.

==========================
```

---

## LangSmith Tracing

LangSmith tracing is enabled using environment variables.

```env
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=<your-api-key>
LANGCHAIN_PROJECT=langchain-assignment
```

When the application runs successfully, LangSmith automatically records:

* User prompt
* Model response
* Execution metadata
* Token usage
* Latency information

These traces can be viewed in the LangSmith dashboard.

---

## Technologies Used

* Python
* LangChain
* OpenAI
* LangSmith
* python-dotenv

---

## Dependencies

```txt
langchain
langchain-openai
langsmith
python-dotenv
```

---

## Assignment Requirements Mapping

| Requirement                            | Status        |
| -------------------------------------- | ------------- |
| Use LangChain framework                | ✅ Implemented |
| Do not call OpenAI API directly        | ✅ Implemented |
| Send prompt to OpenAI chat model       | ✅ Implemented |
| Print response in terminal             | ✅ Implemented |
| Enable LangSmith tracing               | ✅ Implemented |
| Read API keys from `.env`              | ✅ Implemented |
| No hard-coded secrets                  | ✅ Implemented |
| Single file implementation (`main.py`) | ✅ Implemented |

---

## Author

Assignment Submission – LangChain OpenAI Chat Application with LangSmith Tracing.
