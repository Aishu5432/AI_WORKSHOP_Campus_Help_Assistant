from rag import retrieve_docs
from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

question = "What is minimum attendance?"

docs = retrieve_docs(question)

context = ""

for doc in docs:
    context += doc.page_content + "\n"

prompt = f"""
Answer the question only using the context below.

Context:

{context}

Question:

{question}
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print(response.text)