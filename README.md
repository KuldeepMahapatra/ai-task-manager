# 🧠 AI Task Manager (Desktop App)

## Features
- Add tasks with intelligent priority prediction using OpenAI GPT (fallback to BERT).
- Task categories: Do First, Schedule, Delegate, Eliminate.
- View, delete, and recommend next task.
- Sync task due dates to Google Calendar (mocked in this version).
- Cross-platform GUI using Tkinter.

## How to Run

### 1. Install Requirements
```bash
pip install openai transformers torch tk
```

### 2. Set OpenAI API Key
In `ai_classifier.py`, replace:
```python
openai.api_key = "your-openai-api-key"
```

### 3. Run the App
```bash
python app.py
```

## Notes
- Google Calendar sync is mocked with a print statement.
- You can implement full Google API integration with OAuth2 using the `google-api-python-client`.

Enjoy productivity with AI 🚀
