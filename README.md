# Quiz Agent - LLM Analysis Quiz Solver

An autonomous agent that solves data analysis quizzes using LLM-powered reasoning and code generation.

## 🌟 Features

- **Autonomous Quiz Solving**: Automatically scrapes quiz pages, analyzes questions, and generates solutions
- **LLM-Powered Analysis**: Uses Google Gemini to understand questions and plan solutions
- **Dynamic Code Generation**: Generates and executes Python code for data analysis tasks
- **Quiz Chain Handling**: Automatically proceeds through multi-quiz challenges
- **RESTful API**: FastAPI-based endpoint for receiving quiz tasks
- **Background Processing**: Non-blocking task execution to prevent timeouts
- **Comprehensive Testing**: Built-in test suite for verification

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Git
- Google Gemini API key

### Local Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/quiz-agent.git
   cd quiz-agent
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers**:
   ```bash
   playwright install chromium
   ```

4. **Configure environment variables**:
   Create a `.env` file in the project root:
   ```env
   AIPROXY_TOKEN=your_gemini_api_key
   EMAIL=your.email@example.com
   SECRET=your_secret_string
   ```

5. **Run the application**:
   ```bash
   python run.py
   ```
   The server will start at `http://127.0.0.1:8000`

6. **Test the application**:
   ```bash
   python comprehensive_test.py
   ```

## 📡 API Endpoints

### Health Check
```bash
GET /health
```
Returns: `{"status": "healthy"}`

### Submit Quiz Task
```bash
POST /run
Content-Type: application/json

{
  "email": "your.email@example.com",
  "secret": "your_secret",
  "url": "https://quiz-url.com"
}
```
Returns: `{"status": "ok", "message": "Task started"}`

## 🐳 Deployment

### Deploy to Render

1. Push code to GitHub
2. Create a new Web Service on [Render](https://render.com)
3. Connect your GitHub repository
4. Set runtime to **Docker**
5. Add environment variables:
   - `AIPROXY_TOKEN`
   - `EMAIL`
   - `SECRET`
6. Deploy!

Detailed deployment guide: See [DEPLOYMENT.md](DEPLOYMENT.md)

## 🧪 Testing

### Run All Tests
```bash
python comprehensive_test.py
```

### Run Local Tests
```bash
python test_local.py
```

### Run Validation Suite
```bash
python verify_all.py
```

## 📁 Project Structure

```
quiz-agent/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application
│   ├── agent.py         # Quiz solving agent
│   ├── models.py        # Pydantic models
│   └── tools.py         # Web scraping, code execution, etc.
├── Dockerfile           # Docker configuration
├── requirements.txt     # Python dependencies
├── run.py              # Application entry point
├── comprehensive_test.py
├── test_local.py
└── verify_all.py
```

## 🔧 How It Works

1. **Receive Task**: API endpoint receives quiz URL via POST request
2. **Scrape Page**: Agent uses Playwright to scrape quiz content
3. **Analyze Question**: LLM analyzes the question and plans solution
4. **Generate Code**: LLM generates Python code to solve the problem
5. **Execute Code**: Code runs in isolated subprocess
6. **Submit Answer**: Agent POSTs answer to submission endpoint
7. **Handle Chain**: If next URL provided, repeat process

## 🛡️ Security

- Secret validation (returns 403 on invalid secret)
- Input validation (returns 400 on malformed JSON)
- Code execution timeout (30 seconds)
- Browser timeout (60 seconds)

## 📝 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `AIPROXY_TOKEN` | Google Gemini API key | Yes |
| `EMAIL` | Student email | Yes |
| `SECRET` | Project secret | Yes |

## 🎯 Testing Proof

All tests passed (5/5):
- ✅ Health Check (200 OK)
- ✅ Valid Request (200 OK)
- ✅ Invalid Secret (403 Forbidden)
- ✅ Invalid JSON (400 Bad Request)
- ✅ Functional Demo Test

## 📄 License

This project is created for IIT Madras TDS Project 2.

## 👤 Author

- Email: 22f2000647@ds.study.iitm.ac.in
- Project: LLM Analysis Quiz Agent

## 🙏 Acknowledgments

- Google Gemini AI for LLM capabilities
- Playwright for web scraping
- FastAPI for the web framework
