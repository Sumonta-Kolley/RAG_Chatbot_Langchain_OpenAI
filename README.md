<div align="center">
 
# 📚 RAG Chatbot with LangChain & OpenAI
 
### Chat with your own documents. Ask questions about a text file or a PDF, and get answers grounded in the content, with follow-up memory in a Streamlit app.
 
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-RAG-1C3C3C?logo=langchain&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-LLM%20%2B%20Embeddings-412991?logo=openai&logoColor=white)
![Chroma](https://img.shields.io/badge/ChromaDB-Vector%20Store-FF6B35)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20UI-FF4B4B?logo=streamlit&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermediate-F5C15D)
 
</div>
 
---
 
## 📑 Table of Contents
 
- [✨ Features](#-features)
- [🧠 What Is RAG?](#-what-is-rag)
- [🧭 How It Works](#-how-it-works)
- [🧰 Tech Stack](#-tech-stack)
- [📂 Project Structure](#-project-structure)
- [🆚 The Scripts](#-the-scripts)
- [📄 The Sample Data](#-the-sample-data)
- [🚀 Getting Started (Step by Step)](#-getting-started-step-by-step)
- [💬 Example Questions](#-example-questions)
- [⚙️ Customising the Project](#️-customising-the-project)
- [🧯 Troubleshooting](#-troubleshooting)
- [📌 Known Limitations](#-known-limitations)
- [🗺️ Ideas for Improvement](#️-ideas-for-improvement)
- [📄 License](#-license)
 
---
 
## ✨ Features
 
| | Feature | Description |
|---|---|---|
| 📝 | **Chat with a text file** | Ask questions about a product FAQ file. |
| 📕 | **Chat with a PDF** | Ask questions about an academic research PDF, page by page. |
| 💬 | **Follow-up questions** | The Streamlit app rewrites follow-ups such as "what colours does it come in?" into complete questions. |
| 🏢 | **Policy document loader** | Loads a folder of company policy files, ready for a larger RAG pipeline. |
| 🛡️ | **Grounded answers** | The prompt tells the model to use only the supplied context and to say "I don't know" otherwise. |
| ✂️ | **Smart chunking** | Documents are split into overlapping pieces so retrieval stays accurate. |
| 🔑 | **Safe key loading** | The API key is read from a `.env` file, not written in the code. |
 
---
 
## 🧠 What Is RAG?
 
**RAG** stands for **Retrieval-Augmented Generation**. A language model doesn't know your private documents, such as admission rules, company policies or product FAQs. RAG fixes that:
 
1. **Retrieve:** find the few pieces of your documents most relevant to the question.
2. **Augment:** place those pieces into the prompt as context.
3. **Generate:** the model writes an answer based on that context.
 
This is why documents are split into **chunks**: sending a whole PDF with every question is slow and expensive, so only the relevant chunks are sent.
 
| Term | Meaning |
|---|---|
| **Chunk size** | Roughly how many characters each piece holds (`1000` in these scripts). |
| **Chunk overlap** | Characters repeated between neighbouring chunks (`200`), so a sentence cut at the edge isn't lost. |
| **Embedding** | A list of numbers that represents the meaning of a chunk. |
| **Vector store** | A database (Chroma here) that finds the chunks closest in meaning to your question. |
 
---
 
## 🧭 How It Works
 
```mermaid
flowchart TB
    subgraph S1["1️⃣ Ingestion (once per run)"]
        D["📄 Document<br/>(text file or PDF)"] --> SP["✂️ Split into chunks"]
        SP --> EM["🔢 Embed each chunk<br/>OpenAIEmbeddings"]
        EM --> DB[("🗄️ Chroma<br/>vector store")]
    end
    subgraph S2["2️⃣ Question answering"]
        Q["❓ Your question"] --> QE["🔢 Embed the question"]
        QE --> DB
        DB --> CTX["📚 Most relevant chunks"]
        CTX --> LLM["🤖 ChatOpenAI<br/>context + question"]
        Q --> LLM
        LLM --> A["💬 Answer (max 3 sentences)"]
    end
```
 
**With follow-up memory (the Streamlit app):** before searching, a first model call rewrites your latest message into a standalone question using the chat history. Then the normal retrieve-and-answer steps run.
 
---
 
## 🧰 Tech Stack
 
| Tool | Used for |
|---|---|
| **Python** | Application code |
| **LangChain** (`langchain-core`, `langchain-classic`, `langchain-community`) | Prompts, retrieval chains and chat history |
| **langchain-openai** + **OpenAI** | Embeddings and the chat model |
| **ChromaDB** (`langchain-chroma`) | Vector store |
| **langchain-text-splitters** | Splitting documents into chunks |
| **pypdf** | Reading text from PDF pages |
| **Streamlit** | Web interface |
| **python-dotenv** | Loading the API key from `.env` |
 
---
 
## 📂 Project Structure
 
```text
rag-chatbot-langchain-openai/
├── rag_text_cli.py                 # 📝 RAG over a text file (terminal)
├── rag_pdf_cli.py                  # 📕 RAG over a PDF (terminal)
├── rag_history_aware_app.py        # 💬 RAG with follow-up memory (Streamlit)
├── policy_docs_loader_cli.py       # 🏢 Loads policy documents (first step of a bigger pipeline)
├── product_data.txt                # 🛒 Sample FAQ data
├── academic_research_data.pdf      # 🌊 Sample research PDF
├── policy_documents/
│   ├── company_policy.txt          # 🏢 Sample company rules
│   └── leave_policy.txt            # 🌴 Sample leave rules
├── requirements.txt                # 📋 Dependencies (see Step 3)
├── .env                            # 🔑 Your API key (create this yourself, never upload it)
├── .gitignore                      # 🚫 Keeps .env and databases out of GitHub
├── LICENSE                         # 📄 MIT License
└── README.md
```
 
> 📁 `policy_docs_loader_cli.py` looks for a folder named `policy_documents` next to the script. Put `company_policy.txt` and `leave_policy.txt` inside it.
 
---
 
## 🆚 The Scripts
 
| File | Interface | Data | Memory? | What it teaches |
|---|---|---|---|---|
| `rag_text_cli.py` | Terminal | `product_data.txt` | ❌ | The basic RAG chain: split, embed, retrieve, answer |
| `rag_pdf_cli.py` | Terminal | `academic_research_data.pdf` | ❌ | Reading a PDF page by page, with page numbers saved as metadata |
| `rag_history_aware_app.py` | Web (Streamlit) | `product_data.txt` | ✅ | A history-aware retriever that understands follow-up questions |
| `policy_docs_loader_cli.py` | Terminal | `policy_documents/*.txt` | ❌ | Loading many files into LangChain `Document` objects |
 
> ℹ️ `policy_docs_loader_cli.py` only **loads and prints** the documents. Its notes at the top describe a planned pipeline (chunking, embedding, a vector database and an LLM), which is the natural next step for this project.
 
---
 
## 📄 The Sample Data
 
| File | What it contains |
|---|---|
| `product_data.txt` | An e-commerce FAQ: products, orders, shipping, returns, account help, and sample customer queries with replies. |
| `academic_research_data.pdf` | A 3-page list of marine research papers on climate change: titles, authors, journals, years, abstracts and key findings. |
| `policy_documents/company_policy.txt` | General rules for the fictional company ABC Limited: hours, dress code, security, travel, conduct and resignation. |
| `policy_documents/leave_policy.txt` | Detailed leave rules for ABC Limited: annual, sick, casual, parental, bereavement and more. |
 
---
 
## 🚀 Getting Started (Step by Step)
 
### ✅ Prerequisites
 
- **Python 3.10 or newer**
- **pip**
- An **OpenAI API key** from [platform.openai.com](https://platform.openai.com/api-keys). API use may require billing to be set up.
 
---
 
### Step 1 · Get the project
 
```bash
git clone <your-repository-url>
cd rag-chatbot-langchain-openai
```
 
Or download the ZIP and extract it.
 
---
 
### Step 2 · Create a virtual environment
 
**Windows (PowerShell)**
 
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```
 
**macOS / Linux**
 
```bash
python3 -m venv .venv
source .venv/bin/activate
```
 
✅ You should see `(.venv)` at the start of your prompt.
 
---
 
### Step 3 · Install dependencies
 
Create a file named `requirements.txt` with these lines:
 
```text
langchain-core
langchain-classic
langchain-community
langchain-openai
langchain-chroma
langchain-text-splitters
pypdf
python-dotenv
streamlit
```
 
Then install:
 
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```
 
---
 
### Step 4 · Add your API key 🔑
 
Create a file named **`.env`** in the project folder with this one line:
 
```env
OPENAI_API_KEY=your_api_key_here
```
 
- No quotes and no spaces around `=`.
- The file name starts with a dot and has no other extension (not `.env.txt`).
 
> 🔒 **Never upload `.env` to GitHub.** Add it to `.gitignore` first (see the Troubleshooting section).
 
---
 
### Step 5 · Run a script 🚀
 
**📝 Chat with the text file**
 
```bash
python rag_text_cli.py
```
 
**📕 Chat with the PDF**
 
```bash
python rag_pdf_cli.py
```
 
**💬 Chat with memory (web app)**
 
```bash
streamlit run rag_history_aware_app.py
```
 
**🏢 Load the policy documents**
 
```bash
python policy_docs_loader_cli.py
```
 
The terminal scripts ask **one question** and then finish. For the web app, open the URL Streamlit prints (usually **http://localhost:8501**), type a question and press **Enter**.
 
> If `streamlit` isn't found, use `python -m streamlit run rag_history_aware_app.py`.
 
---
 
## 💬 Example Questions
 
### 🛒 Product FAQ (`rag_text_cli.py` and the web app)
 
| Question | Answer found in the data |
|---|---|
| *What are the features of the XYZ smartphone?* | 6.5-inch display, 128GB storage, 6GB RAM, 48MP camera, 4000mAh battery |
| *What is your return policy?* | Returns within 30 days, in original packaging and unused condition |
| *How long does shipping take?* | Standard 5-7 business days, expedited 2-3 business days |
| *Can I cancel my order?* | Yes, within 24 hours of placing it |
| *What is the capital of France?* | The coach should say it **doesn't know**, because it's not in the document |
 
**Try follow-ups in the web app** (this is where memory shines):
 
| Turn | You | What happens |
|---|---|---|
| 1 | *"Tell me about the XYZ smartphone."* | Features are listed. |
| 2 | *"What colours does it come in?"* | The question is rewritten as "What colours does the XYZ smartphone come in?" and answered from the data. |
 
### 🌊 Research PDF (`rag_pdf_cli.py`)
 
| Question | Answer found in the PDF |
|---|---|
| *Which study looks at coral reefs?* | "Impact of Climate Change on Coral Reefs" (Smith and Johnson, 2023) |
| *Who wrote the paper on ocean acidification?* | E. Brown and F. Wilson (2024) |
| *Which journal published the sea level rise study?* | Coastal Management Journal |
 
> 🧪 **A useful experiment with the policy files:** the two policy documents disagree in places. For example, `company_policy.txt` says employees get **20** days of annual leave, while `leave_policy.txt` says **22**. When you build a full RAG chatbot over both, ask about annual leave and see which answer you get. This shows why **citing sources** and having a **single trusted version** of each policy matters.
 
---
 
## ⚙️ Customising the Project
 
| What to change | Where |
|---|---|
| **Your own text file** | Replace `product_data.txt`, or change the file name in the script. |
| **Your own PDF** | Replace `academic_research_data.pdf`, or change the file name in `rag_pdf_cli.py`. |
| **Chunk size and overlap** | `RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)` |
| **Number of chunks retrieved** | `vector_store.as_retriever(search_kwargs={"k": 3})`. The default is 4. |
| **Answer length and style** | The system prompt ("Limit your response to three concise sentences"). |
| **The chat model** | `model="..."` in `ChatOpenAI(...)`. |
| **Saving the database** | `Chroma.from_documents(chunks, embeddings, persist_directory="./chroma_db")` |
 
> 💡 The scripts don't all use the same model name. Set `model=` in each file to a model your account can use.
 
---
 
## 🧯 Troubleshooting
 
| Problem | Fix |
|---|---|
| `openai.OpenAIError: The api_key client option must be set` | Check that your `.env` exists in the project folder, contains `OPENAI_API_KEY=...`, and isn't named `.env.txt`. |
| `AuthenticationError` / 401 | Copy a fresh key and remove extra spaces or quotes. |
| `model_not_found` | The model name in the file isn't available to your account. Change `model=`. |
| `429` quota or rate-limit error | Wait a moment, or check your usage and billing settings. |
| `ModuleNotFoundError: No module named 'langchain_classic'` | Run `pip install langchain-classic`. Newer LangChain versions moved the older chain helpers there. |
| `ModuleNotFoundError: No module named 'pypdf'` | Run `pip install pypdf`. |
| `ModuleNotFoundError: No module named 'langchain_chroma'` | Run `pip install langchain-chroma`. |
| `FileNotFoundError` for a data file | Run the script from the project folder and check the file name. |
| The policy loader prints nothing | The `policy_documents` folder is missing or empty. Create it and add the `.txt` files. |
| The answer says "I don't know" | The answer may not be in the document, or the right chunk wasn't retrieved. Try rephrasing, or raise `k`. |
| `streamlit` not recognised | Use `python -m streamlit run rag_history_aware_app.py`. |
 
### Keep your key private (`.gitignore`)
 
Create a `.gitignore` file containing:
 
```text
.venv/
__pycache__/
*.pyc
.env
chroma_db/
```
 
---
 
## 📌 Known Limitations
 
- 🔁 **Rebuilt every run.** The vector store lives in memory, so documents are re-embedded each time you run a script, which costs a little time and credit.
- 🌐 **Re-embedding in the web app.** Streamlit re-runs the whole script after every question, so the FAQ is split and embedded again each time. Caching it would fix this.
- 🔂 **One question per run.** The terminal scripts answer a single question and exit.
- 🧠 **Single shared chat.** The web app uses one fixed session ID, so there is only one conversation.
- ✂️ **PDF text can be cut off.** Some abstracts in the sample PDF appear to end mid-sentence, so answers about them may be incomplete. Scanned PDFs without selectable text won't work at all.
- 📏 **Short answers.** The prompt limits replies to three sentences, which is good for demos but may cut off detail.
- 🏢 **The policy documents aren't connected to a chatbot yet.** Only the loader exists, and the two policy files contain conflicting numbers.
- 🤖 AI answers can still be wrong. Verify anything important against the source document.
- 🎓 These are learning scripts, not a production system.
 
---
 
## 🗺️ Ideas for Improvement
 
- [ ] Cache the vector store in Streamlit (`st.cache_resource`) so it's built only once
- [ ] Save Chroma to disk with `persist_directory`
- [ ] Add a loop so the terminal scripts can answer many questions
- [ ] Show the **source chunks and page numbers** under every answer
- [ ] Add a PDF upload box to the web app
- [ ] Finish the policy-document chatbot (chunk, embed, retrieve, answer), and test it on the conflicting leave rules
- [ ] Try a hosted vector database such as Pinecone
- [ ] Show the conversation as chat bubbles with `st.chat_message`
- [ ] Add an evaluation list of questions and expected answers
 
---
 
## 📄 License
 
This project is licensed under the [MIT License](LICENSE).
 
---
 
<div align="center">
 
**Built for learning 🎓 · Powered by LangChain 🦜 and OpenAI · Your documents, your answers 📚**
 
⭐ If this project helped you, consider giving it a star!
 
</div>
 
