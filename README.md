# Local AI Assistant

A coding assistant that runs on my own computer.
It uses Ollama and a Gradio web page.

## Model
qwen2.5-coder:1.5b

## How to run

1. Install Ollama and download the model:

   ollama pull qwen2.5-coder:1.5b

2. Install the libraries:

   pip install -r requirements.txt

3. Start the app:

   python app/main.py

4. Open this link in your browser:

   http://127.0.0.1:7860

## How to use
Type what function you want, then click Submit.
The AI will write the code for you.