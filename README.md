# 🤖 AI Chatbot

A production-ready AI chatbot built with **Python**, **Streamlit**, and **Groq's OpenAI-compatible API**. This project demonstrates how to build a modular AI application by separating the user interface, configuration, and LLM communication layers.

## 🌐 Live Demo

https://syedabbasak-ai-chatbot.streamlit.app
---

# 📌 Project Overview

This application allows users to interact with a Large Language Model (LLM) through a simple web interface built with Streamlit.

The project follows software engineering best practices by separating responsibilities into different modules:

- Configuration Management
- LLM Service Layer
- User Interface
- Environment Variable Management
- Version Control with Git & GitHub

Instead of placing all logic inside one file, the application is designed to be scalable and easy to maintain.

---

# 🚀 Features

- AI chatbot powered by Groq
- GPT-OSS-120B model integration
- Streamlit web interface
- Modular project architecture
- Secure API key management using `.env`
- Clean project structure
- Git version control

---

# 🏗 Architecture

```
                User
                  │
                  ▼
        Streamlit Interface
                  │
                  ▼
              app.py
                  │
                  ▼
             src/llm.py
                  │
                  ▼
         Groq OpenAI API
                  │
                  ▼
          GPT-OSS-120B Model
                  │
                  ▼
             AI Response
```

---

# 📂 Project Structure

```
01-ai-chatbot/
│
├── app.py                 # Streamlit application
├── config.py              # Loads environment variables
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── llm.py             # LLM communication
│   ├── prompt.py          # Prompt templates
│   ├── ui.py              # UI helper functions
│   └── utils.py           # Utility functions
│
├── assets/
└── screenshots/
```

---

# ⚙ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend |
| Streamlit | Frontend |
| Groq API | LLM Provider |
| OpenAI SDK | API Client |
| Git | Version Control |
| GitHub | Source Code Hosting |

---

# ⚡ Installation

Clone the repository

```bash
git clone https://github.com/syedabbasak/01-ai-chatbot.git
```

Move into the project

```bash
cd 01-ai-chatbot
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GROQ_API_KEY=YOUR_API_KEY
MODEL_NAME=openai/gpt-oss-120b
```

Run the application

```bash
streamlit run app.py
```

---

# 📸 Screenshots

## Home Screen

![alt text](image.png)

---

## Chat Response

![alt text](image-1.png)

---

## Code Generation Example

![alt text](image-2.png)

---

# 🗺 Roadmap

Current Version

- ✅ Basic Chatbot
- ✅ Groq Integration
- ✅ Modular Architecture

Upcoming Features

- Chat History
- Session Memory
- ChatGPT-style UI
- Streaming Responses
- PDF RAG
- SQL Agent
- Multi-Agent Workflow
- Docker Support
- AWS Deployment

---

# 📚 What I Learned

While building this project, I learned:

- Working with OpenAI-compatible APIs
- Streamlit application development
- Environment variable management
- Software project structure
- Git & GitHub workflow
- Modular Python architecture

---

# 👨‍💻 Author

**Syed Abbas**

GitHub: https://github.com/syedabbasak

---

# ⭐ If you like this project

Feel free to star the repository.