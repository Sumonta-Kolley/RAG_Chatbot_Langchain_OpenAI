"""
What is RAG?

Rag stands for Retrieval Augmented Generation.
A college chatbot may need 2 answer from internal admission rules,
attendance policy, fees structure and payment information.

a rab based applycayion retrives relevent informathion andprovides to the llm.

step 1:
RAG document ingestion 

a>company pdf/text doc
b>document loading
c>Text Splitting / chunking
d>Gemini Embedding Model
e>PineCone Vector Database

2>
RAG Question-answering
a>student question
b>question embedding 
c> pinecone retrival
d>relivent context + question 
e> gemini llm
f>final answer


interview question ...
WHY document splitting?

A large pdf may contain lots of pages rather than sending the entire doc
for every question , divide it into small meaningful pieces called CHUNKS


WHAT IS CHUNK SIZE AND OVERLAP?

Chunk size is the approximate size of each text chunk.
chenk overlap retails some text from the previous chunk in the next chunk.
chunk_size=500 and chunk_overlap=100
for approx 500-character chunks with 100 characters of overlap


create a sample company documents 

load text documents 
"""
from pathlib import Path
from langchain_core.documents import Document

folder = Path(__file__).resolve().parent / "policy_documents"
documents = []

for file_path in sorted(folder.glob("*.txt")):
    text = file_path.read_text(encoding="utf-8")
    doc = Document(page_content=text, metadata={"source": str(file_path)})
    documents.append(doc)

for d in documents:
    print("source: ", d.metadata)
    print(d.page_content)
    print("--------------------------")
