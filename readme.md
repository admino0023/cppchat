# 🤖 Agentic AI Assistant

An intelligent AI assistant built using **Streamlit**, **LangChain**, and **Ollama** that leverages Agentic AI principles to answer user queries using a locally hosted Large Language Model (LLM).

## 🚀 Features

- 💬 Interactive chatbot interface with Streamlit
- 🧠 Powered by LangChain for prompt orchestration
- 🤖 Uses Ollama to run local LLMs (Gemma 2, Llama 3, Mistral, etc.)
- ⚡ Fast, lightweight, and privacy-focused
- 🔄 Modular architecture for easy customization
- 💻 Runs completely on your local machine

## 🛠️ Tech Stack

- Python 3.10+
- Streamlit
- LangChain
- LangChain Community
- Ollama
- Gemma 2 (or any Ollama-supported model)

## 📂 Project Structure

```
agentic-ai/
│── app.py
│── requirements.txt
│── README.md
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/agentic-ai.git
cd agentic-ai
```

### 2. Create a virtual environment

```bash
python -m venv myenv
```

### 3. Activate the virtual environment

**Windows**

```bash
myenv\Scripts\activate
```

**Linux/macOS**

```bash
source myenv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 📦 Install Ollama

Download and install Ollama from:

https://ollama.com/download

Pull the model:

```bash
ollama pull gemma2:2b
```

Start Ollama:

```bash
ollama serve
```

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will be available at:

```
http://localhost:8501
```

## 💡 How It Works

1. User enters a question.
2. Streamlit captures the input.
3. LangChain formats the prompt.
4. Ollama processes the prompt using a local LLM.
5. The AI-generated response is displayed in the web interface.

## 📸 Demo

Add screenshots or GIFs here.

```
screenshots/home.png
```

## 🔮 Future Improvements

- Multi-Agent Workflow
- Memory Support
- RAG Integration
- PDF Chat
- Web Search Tools
- Voice Assistant
- Conversation History
- Authentication
- Docker Deployment

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push the branch
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Aditya Jadhav**

GitHub: https://github.com/your-admino0023
