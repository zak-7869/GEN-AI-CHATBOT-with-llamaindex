# Gen-AI Chatbot with LlamaIndex

An advanced, data-driven conversational framework implemented using **LlamaIndex** to build an intelligent **Generative AI Chatbot**. This system specializes in ingestion, indexing, and querying private or external unstructured data, allowing the chatbot to provide highly context-aware and accurate responses based on your data sources.

## 🚀 Key Features
* **Data-Grounded Conversations:** Powered by LlamaIndex to effortlessly bridge the gap between custom data silos and Large Language Models.
* **Efficient Query Engines:** Utilizes specialized index routers to search, retrieve, and synthesize answers smoothly.
* **Context Retention:** Maintains conversational flow while ensuring responses remain anchored to indexed knowledge databases.

## 🏗️ System Architecture

The workflow follows a structured RAG (Retrieval-Augmented Generation) pattern managed by LlamaIndex:

📥 Data Ingestion         🗂️ Indexing Phase          🔍 Query & Synthesis+-------------------+     +-------------------+     +---------------------+|  Unstructured Data|     |   Document Chunks |     | User Query          ||  (PDFs, TXT, etc.)|     |         +         |     |          +          |+---------+---------+     |   Vector Embeddings|     |  Vector DB Search   ||               +---------+---------+     +----------+----------+v                         |                          |+---------+---------+               v                          v|  LlamaIndex Reader| --->+---------+---------+     +----------+----------+|  & Data Parsers   |     |    Vector Store   | --->|  LLM Context Fusion |+-------------------+     | (Storage/Index Context) |  & Final Generation |+-------------------+     +----------+----------+|v💬 Chatbot Response

3. **Vector Indexing:** Nodes and embeddings are stored inside a localized or cloud vector index wrapper for quick similarity lookups.
4. **Retrieval & Generation:** When a user chats with the bot, the system queries the index context, retrieves the most relevant nodes, and pipes them alongside the user's message to the LLM to generate a factual response.

## 🛠️ Tech Stack
* **Framework:** LlamaIndex (formerly GPT Index)
* **Vector Storage:** Simple Vector Store / VectorIndex
* **Language:** Python 3.10+

## 📁 Repository Structure
* `app.py`: Initial core implementation setup handling indexing workflows, base LLM parsing settings, and standard chat routing.
* `app1.py`: Alternative script variant or extended application interface featuring UI endpoints, optimized query engine loops, or custom prompt configurations.

## ⚙️ Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com
cd GEN-AI-CHATBOT-with-llamaindex
```

### 2. Set Up a Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install llama-index python-dotenv
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory and supply your LLM provider api key:
```env
OPENAI_API_KEY=your_openai_api_key_here
# OR if using other engines like Groq / Anthropic
GROQ_API_KEY=your_groq_api_key_here
```

### 5. Run the Application
Execute your preferred application entry file:
```bash
python app.py
```

## 📝 License
This project is open-source and available under the MIT License.
