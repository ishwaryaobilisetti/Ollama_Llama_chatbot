# Setup Instructions

Follow these steps to set up and run the chatbot locally.

## 1. Install Ollama
Download and install Ollama from [ollama.com](https://ollama.com).

## 2. Pull the Model
Open your terminal and run:
```bash
ollama pull llama3.2:3b
```

## 3. Python Environment Setup
Create a virtual environment and install dependencies:
```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# Unix/macOS
source venv/bin/activate

pip install requests datasets
```

## 4. Run the Chatbot
Ensure Ollama is running, then execute:
```bash
python chatbot.py
```

## 5. Evaluation
After running the script, open `eval/results.md` and manually score the responses according to the rubric provided in the file.
