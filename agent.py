from typing import TypedDict

from langgraph.graph import StateGraph
from langgraph.graph import END

from rag import retrieve_docs
from approval import needs_approval

from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# STATE

class AgentState(TypedDict):
    question: str
    answer: str

# MAIN NODE

def retrieve_node(state):

    question = state["question"]

    # HUMAN APPROVAL CHECK

    if needs_approval(question):

        return {
            "answer":
            "⚠ This query requires administrator approval."
        }

    # RETRIEVE DOCUMENTS

    docs = retrieve_docs(question)

    context = ""

    for doc in docs:

        context += doc.page_content + "\n"

    # RAG PROMPT

    prompt = f"""
You are a Campus Help Assistant.

Answer ONLY using the provided context.

If the answer is not available in the context,
reply:

'I could not find this information in the university documents.'

Context:

{context}

Question:

{question}
"""

    # GEMINI

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return {
        "answer": response.text
    }

# LANGGRAPH

graph = StateGraph(
    AgentState
)

graph.add_node(
    "retrieve",
    retrieve_node
)

graph.set_entry_point(
    "retrieve"
)

graph.add_edge(
    "retrieve",
    END
)

agent = graph.compile()