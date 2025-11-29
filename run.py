import sys
import asyncio
import uvicorn

if __name__ == "__main__":
    # Set the event loop policy for Windows to support subprocesses (needed for Playwright)
    if sys.platform == 'win32':
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

    # Run Uvicorn programmatically
    # We use "app.main:app" string to enable reload support if needed, 
    # but reload might reset the policy in the new process if not careful.
    # However, for the main process, this is crucial.
    # To be safe with reload, we might need this policy in main.py as well (which we added),
    # but running from here ensures the initial start is correct.
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
