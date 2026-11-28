# AI Code Review & Debugging Assistant

A beginner-friendly Flask application that performs local Python static checks and requests an AI-powered code review through the OpenAI API.

## Features
- Parses Python source with the built-in `ast` module.
- Counts functions, classes, and imports.
- Flags a few risky patterns such as `eval()` and `exec()`.
- Requests AI feedback on potential bugs, security/reliability concerns, and improvements.
- Includes basic automated tests.

## Safety and limitations
- Submitted code is parsed but **never executed** by this application.
- When an API key is configured, the submitted source code is sent to the configured AI provider for review. Do not submit secrets, personal information, or confidential code.
- Static checks are educational examples, not a full security scanner.
- AI suggestions can be incorrect. Review and test all suggestions yourself.
- This starter project does not claim that AI output has been verified by execution.

## Requirements
- Python 3.10+
- An OpenAI API key for AI review (local checks work without one)

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and replace `your_api_key_here` with your API key. Keep `.env` private and never upload it to GitHub.

## Run
```powershell
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## Run tests
```powershell
python -m unittest discover -s tests -v
```

## Project structure
```text
app.py
utils/
  code_analyzer.py
  ai_reviewer.py
templates/
  index.html
static/
  style.css
tests/
  test_code_analyzer.py
requirements.txt
.env.example
.gitignore
README.md
```

## Future improvements
- Add user accounts and saved review history.
- Add support for additional languages.
- Add configurable review categories.
- Add secure sandboxed test execution in a separate isolated service.
