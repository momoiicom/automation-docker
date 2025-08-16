from fastapi import FastAPI, Body
import os
import google.generativeai as genai

# Configure Gemini
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-1.5-flash")

app = FastAPI()

@app.post("/generate")
async def generate(prompt: str = Body(..., embed=True)):
    """
    Generate text from a prompt using Gemini.
    """
    response = model.generate_content(prompt)
    return {"response": response.text}

