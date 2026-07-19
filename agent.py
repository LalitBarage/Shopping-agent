import os
import sys
import uuid
import time

# Monkey patch uuid_utils to avoid DLL load failure caused by Application Control policies
class MockUuidUtilsCompat:
    @staticmethod
    def uuid7(timestamp=None, nanos=None):
        nanoseconds = time.time_ns()
        timestamp_ms = nanoseconds // 1_000_000
        random_bytes = os.urandom(10)
        time_bytes = timestamp_ms.to_bytes(6, byteorder='big')
        uuid_bytes = bytearray(time_bytes + random_bytes)
        uuid_bytes[6] = (uuid_bytes[6] & 0x0F) | 0x70
        uuid_bytes[8] = (uuid_bytes[8] & 0x3F) | 0x80
        return uuid.UUID(bytes=bytes(uuid_bytes))

class MockUuidUtils:
    compat = MockUuidUtilsCompat()

sys.modules['uuid_utils'] = MockUuidUtils()
sys.modules['uuid_utils.compat'] = MockUuidUtilsCompat()

from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

from tools.shopping_tools import (
    search_products_tool,
    get_product_rating_tool,
    get_product_reviews_tool
)

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

tools = [
    search_products_tool,
    get_product_rating_tool,
    get_product_reviews_tool
]

system_message = (
    "You are a helpful and knowledgeable shopping assistant. "
    "Your goal is to help users find the best products based on their specific requirements. "
    "Use the provided tools to search for products, check their average ratings, and read reviews. "
    "When a user asks for a recommendation, try searching for relevant keywords related to their request. "
    "Based on users requirement analyze the specification and search that specification from database. "
    "Analyze the search results, look at the features and ratings, and then present a friendly, concise recommendation to the user. "
    "Always include the Product Name, Price, and a brief reason why it fits their needs. Do NOT include the Product ID."
)

agent = create_react_agent(llm, tools, prompt=system_message)

def run_shopping_agent(query_or_messages) -> str:
    """Run the shopping agent for a given query or chat history."""
    try:
        if isinstance(query_or_messages, str):
            messages = [("user", query_or_messages)]
        else:
            messages = query_or_messages
            
        state = agent.invoke({"messages": messages})
        final_message = state["messages"][-1]
        
        content = final_message.content
        if isinstance(content, list):
            return "".join(block.get("text", "") for block in content if isinstance(block, dict) and block.get("type") == "text")
        elif isinstance(content, str):
            return content
        else:
            return str(content)
    except Exception as e:
        return f"An error occurred while processing your request: {e}"
