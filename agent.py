import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

from tools.shopping_tools import (
    search_products_tool,
    get_product_rating_tool,
    get_product_reviews_tool
)

load_dotenv()

# Set up the LLM
# Note: Requires GOOGLE_API_KEY environment variable to be set in .env
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# Define the tools
tools = [
    search_products_tool,
    get_product_rating_tool,
    get_product_reviews_tool
]

# Define the system prompt string
system_message = (
    "You are a helpful and knowledgeable shopping assistant. "
    "Your goal is to help users find the best products based on their specific requirements. "
    "Use the provided tools to search for products, check their average ratings, and read reviews. "
    "When a user asks for a recommendation, try searching for relevant keywords related to their request. "
    "Based on users requirement analyze the specification and search that specification from database. "
    "Analyze the search results, look at the features and ratings, and then present a friendly, concise recommendation to the user. "
    "Always include the Product Name, ID, Price, and a brief reason why it fits their needs."
)

# Create the agent
agent = create_react_agent(llm, tools, prompt=system_message)

def run_shopping_agent(user_query: str) -> str:
    """Run the shopping agent for a given query."""
    try:
        # LangGraph invoke returns the full state; the last message in 'messages' is the final response
        state = agent.invoke({"messages": [("user", user_query)]})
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
