import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

# =====================================================
# Load Environment Variables
# =====================================================

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")
langsmith_api_key = os.getenv("LANGCHAIN_API_KEY")

if not openai_api_key:
    raise ValueError("OPENAI_API_KEY is missing in .env file")

if not langsmith_api_key:
    raise ValueError("LANGCHAIN_API_KEY is missing in .env file")

# =====================================================
# LangSmith Tracing Configuration
# =====================================================

os.environ["LANGCHAIN_TRACING_V2"] = os.getenv(
    "LANGCHAIN_TRACING_V2", "true"
)

os.environ["LANGCHAIN_API_KEY"] = langsmith_api_key

os.environ["LANGCHAIN_PROJECT"] = os.getenv(
    "LANGCHAIN_PROJECT",
    "LangChain-Assignment"
)

# =====================================================
# Initialize OpenAI Chat Model via LangChain
# =====================================================

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# =====================================================
# User Prompt
# =====================================================

prompt = "Explain LangChain in 3 simple bullet points."

# =====================================================
# Invoke Model
# =====================================================

response = llm.invoke(
    [HumanMessage(content=prompt)]
)

# =====================================================
# Print Response
# =====================================================

print("\n===== MODEL RESPONSE =====\n")
print(response.content)
print("\n==========================\n")