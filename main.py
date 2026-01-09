import json
from typing import List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

# Define Response Schema
class SentenceResponse(BaseModel):
    word: str = Field(description="The word provided by the user")
    sentences: List[str] = Field(description="A list of 3 natural English sentences using the word")

# Define Request Schema
class WordRequest(BaseModel):
    word: str = Field(..., description="The word to generate sentences for")

app = FastAPI(title="English Word Recommender API")

# Initialize LangChain components
llm = OllamaLLM(model="gemma3:4b")
parser = JsonOutputParser(pydantic_object=SentenceResponse)

template = """
You are an English teacher. 
The user provides a word. 
Recommend 3 natural English sentences using that word.

{format_instructions}

Word: {word}
"""

prompt = ChatPromptTemplate.from_template(
    template=template,
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

chain = prompt | llm | parser

@app.post("/recommend", response_model=SentenceResponse)
async def recommend_sentences(request: WordRequest):
    """
    Receives a word in the request body and returns 3 natural English sentences.
    """
    try:
        response = chain.invoke({"word": request.word})
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating sentences: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
