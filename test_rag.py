from rag import create_vector_db
from rag import retrieve_docs

create_vector_db()

docs = retrieve_docs(
    "What is minimum attendance?"
)

for doc in docs:

    print(doc.page_content)