# Llama 3.2 Vision LaTeX OCR

A local Python tool that converts images of math equations into LaTeX code using the Llama 3.2 Vision model via Ollama.

## Setup
1. Install [Ollama](https://ollama.com).
2. Pull the model: `ollama pull llama3.2-vision`
3. Install dependencies: `pip install -r requirements.txt`

## Usage
```bash
python main.py path/to/image.png