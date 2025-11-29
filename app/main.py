import os
import logging
import sys
import asyncio
from fastapi import FastAPI, HTTPException, BackgroundTasks, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from app.models import TaskRequest
from app.agent import QuizAgent

# Fix for Windows Event Loop (subprocess support)
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

app = FastAPI()

# Custom exception handler for 400 on validation error (Requirement: 400 for malformed/invalid)
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": str(exc)},
    )

EXPECTED_EMAIL = os.getenv("EMAIL")
EXPECTED_SECRET = os.getenv("SECRET")

async def run_agent_task(task_url: str):
    """
    Background task to run the agent.
    """
    logger.info(f"Starting agent task for URL: {task_url}")
    agent = QuizAgent()
    await agent.run(task_url)
    logger.info(f"Agent task finished for URL: {task_url}")

@app.post("/")
@app.post("/run")
async def run_task(task: TaskRequest, background_tasks: BackgroundTasks):
    """
    Endpoint to receive quiz tasks.
    """
    logger.info(f"Received task request from: {task.email}")

    # Validate Secret
    if task.secret != EXPECTED_SECRET:
        logger.warning(f"Invalid secret provided: {task.secret}")
        raise HTTPException(status_code=403, detail="Invalid secret")

    # Validate Email (Optional, but good practice)
    if task.email != EXPECTED_EMAIL:
        logger.warning(f"Email mismatch. Expected {EXPECTED_EMAIL}, got {task.email}")
        # We might not want to hard reject on email if only secret is critical, 
        # but usually they go together. Let's log warning but proceed if secret is correct,
        # or reject. The requirements say "validate the incoming secret".
        # I'll stick to secret validation as the hard gate.

    # Dispatch background task
    background_tasks.add_task(run_agent_task, str(task.url))

    return {"status": "ok", "message": "Task started"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

