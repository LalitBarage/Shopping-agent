from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import run_shopping_agent

app = FastAPI(
    title="AI Shopping Agent API", 
    description="An AI agent to recommend products based on user requirements."
)

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    response: str

@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Shopping Agent API. Go to /docs for interactive testing."}

@app.post("/recommend", response_model=QueryResponse)
def recommend_products(request: QueryRequest):
    if not request.query:
        raise HTTPException(status_code=400, detail="Query cannot be empty.")
    
    # Run the agent to get recommendations
    agent_response = run_shopping_agent(request.query)
    
    return {"response": agent_response}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
