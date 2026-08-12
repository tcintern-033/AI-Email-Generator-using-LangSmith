# AI Email Generator

A Python command-line application that generates polished, context-aware emails using LangChain and Google's Gemini models.

## Features

- Generate emails for common scenarios such as leave requests, meeting proposals, and laptop requests
- Customize tone, length, language, recipient, and sender details
- Save generated emails locally in the generated_emails folder
- Use LangChain and Gemini for prompt-driven email generation

## Requirements

- Python 3.9+
- A Google Gemini API key
- Optional: LangSmith API key for tracing

## Setup

1. Clone the repository
   ```bash
   git clone <your-repository-url>
   cd Ai-Email-Generator-LangSmith
   ```

2. Create and activate a virtual environment
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables
   Copy the example file and update it with your keys:
   ```bash
   copy .env.example .env
   ```

   Example contents:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   LANGSMITH_API_KEY=your_langsmith_api_key_here
   ```

## Run the app

```bash
python app.py
```

The app will prompt you for the email purpose, recipient, tone, length, language, your name, and any extra details.

## Project Structure

- app.py: Main CLI entry point
- email_generator.py: Core email generation chain
- llm.py: Initializes the Gemini model
- prompts.py: Prompt templates for the generator
- utils.py: File-saving utilities
- requirements.txt: Python dependencies

## GitHub Repository Setup

This workspace is prepared with standard repository files such as:
- .gitignore
- LICENSE
- .env.example
- GitHub Actions workflow

No remote push has been performed.
