# LLM Security Helper

A Streamlit application that analyzes code security vulnerabilities and GenAI application specifications using Google Gemini API.

## Features

**Part 1: Code Security Analysis**
- Input: Code snippets
- Output: Security vulnerabilities and recommended fixes

**Part 2: Spec Vulnerability Analysis**
- Input: GenAI/Agentic app specifications
- Output: Vulnerabilities mapped to OWASP Top 10 for LLM and ATLAS framework

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Get Gemini API Key
1. Go to https://makersuite.google.com/app/apikey
2. Create a new API key
3. Copy the key

### 3. Set up environment variables
```bash
cp .env.example .env
```

Edit `.env` and add your API key:
```
GEMINI_API_KEY=your_actual_api_key_here
```

### 4. Run the application
```bash
streamlit run app.py
```

The app will open in your browser at http://localhost:8501

## Usage

### Part 1: Code Security
1. Paste your code in the text area
2. Click "Analyze Code Security"
3. View vulnerabilities and fixes

### Part 2: Spec Vulnerabilities
1. Paste your GenAI app specifications
2. Click "Analyze Vulnerabilities"
3. View OWASP LLM Top 10 and ATLAS framework analysis

## Demo

For live demo, you can either:
- Use the `.env` file with your API key
- Enter API key in the sidebar when the app runs

## Security Notes

- Never commit your `.env` file
- Never share your API key
- The `.gitignore` file protects sensitive files

## Requirements

- Python 3.8+
- Streamlit
- Google Generative AI SDK
