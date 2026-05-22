# 🤖 AI Code Review Agent

An end-to-end agentic pipeline that clones GitHub repos, parses Python code, and provides AI-powered code reviews using Llama 3.3 70B via Groq API.

## ✨ Features

- 🔄 Clone any public GitHub repository
- 🔍 Parse Python files using AST
- 🧠 AI-powered reviews with Llama 3.3 70B (Groq)
- 📊 Interactive Streamlit dashboard
- 🎯 Structured JSON output with severity & confidence scores
- 📥 Export results as JSON/CSV
- 🔒 Detects bugs, security issues, performance problems, style issues

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up API Key
Get your free API key from [console.groq.com](https://console.groq.com)

Create `.env` file:
```bash
cp .env.example .env
# Edit .env and add your GROQ_API_KEY
```

### 3. Run Streamlit Dashboard
```bash
streamlit run ui/dashboard.py
```

### 4. Or Use CLI Mode
```bash
python main.py
```

## 📁 Project Structure

```
ai-code-review-agent/
├── main.py                  # CLI entry point
├── agent/
│   ├── ingestion.py         # GitHub clone logic
│   ├── parser.py            # AST parsing
│   ├── reviewer.py          # Groq API integration
│   └── pipeline.py          # Orchestration
├── ui/
│   └── dashboard.py         # Streamlit UI
├── utils/
│   └── helpers.py           # Utilities
├── .env                     # API keys (create from .env.example)
├── requirements.txt
└── README.md
```

## 🎯 Review Output Schema

```json
{
  "comments": [
    {
      "function_name": "example_func",
      "line_number": 42,
      "category": "security",
      "severity": "high",
      "comment": "SQL injection vulnerability detected",
      "suggestion": "Use parameterized queries",
      "confidence": 95,
      "file_path": "path/to/file.py"
    }
  ]
}
```

### Categories
- `bug` - Logic errors, exceptions
- `security` - Vulnerabilities, unsafe practices
- `performance` - Inefficiencies, bottlenecks
- `style` - PEP 8, naming conventions
- `maintainability` - Code complexity, readability

### Severity Levels
- `critical` 🔴 - Must fix immediately
- `high` 🟠 - Should fix soon
- `medium` 🟡 - Consider fixing
- `low` 🟢 - Nice to have

### Confidence Scores
- `>= 90` 🟢 - Very confident
- `70-89` 🟡 - Moderately confident
- `< 70` 🔴 - Low confidence (verify manually)

## 🛠️ Tech Stack

- **GitPython** - Repository cloning
- **Python AST** - Code parsing
- **Groq SDK** - LLM API (Llama 3.3 70B)
- **Streamlit** - Web dashboard
- **python-dotenv** - Environment management

## 📝 Usage Examples

### Streamlit Dashboard
1. Enter your Groq API key
2. Paste GitHub repo URL
3. Click "Start Review"
4. Filter by severity/category/confidence
5. Download results as JSON/CSV

### CLI Mode
```python
from agent.pipeline import ReviewPipeline

pipeline = ReviewPipeline(groq_api_key="your_key")
comments = pipeline.run("https://github.com/user/repo")
pipeline.cleanup()

print(f"Found {len(comments)} issues")
```

## ⚙️ Configuration

- **Max chunk size**: 100 lines (configurable in `utils/helpers.py`)
- **LLM model**: llama-3.3-70b-versatile
- **Temperature**: 0.3 (for consistent reviews)

## 🔒 Security

- Never commit `.env` file
- API keys are loaded from environment variables
- Temporary repos are cleaned up after review

## 📄 License

MIT

## 🤝 Contributing

Pull requests welcome! Please ensure code follows PEP 8 standards.

---

Built with ❤️ using Llama 3.3 70B via Groq
