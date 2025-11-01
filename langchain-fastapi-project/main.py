# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from chain import run_chain

# Initialize FastAPI application
app = FastAPI(title="LangChain Mini API", version="1.0.0")

# Define the request body schema using Pydantic
class QuestionRequest(BaseModel):
    question: str

# Define the response schema
class AnswerResponse(BaseModel):
    answer: str

@app.get("/")
def read_root():
    return {"message": "Welcome to the LangChain FastAPI endpoint. Go to /docs for API documentation."}

# API endpoint to run the LangChain
@app.post("/ask", response_model=AnswerResponse)
async def ask_question(request: QuestionRequest):
    """
    Sends a question to the LangChain component and returns the answer.
    """
    try:
        # Run the simple LangChain component
        answer = run_chain(request.question)
        return AnswerResponse(answer=answer)
    except Exception as e:
        # Handle potential errors gracefully
        return {"answer": f"An error occurred: {e}"}

# NOTE: You will run this file using Uvicorn, not directly via python main.py