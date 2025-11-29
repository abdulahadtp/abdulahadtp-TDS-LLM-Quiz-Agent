import subprocess
import sys
import os
import httpx
from playwright.async_api import async_playwright
import logging
import json
from typing import Any, Dict

logger = logging.getLogger(__name__)

async def scrape_page(url: str) -> str:
    """
    Scrapes the content of a web page using Playwright.
    Returns the text content of the page.
    """
    logger.info(f"Scraping URL: {url}")
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        try:
            await page.goto(url, timeout=60000)
            # Wait for some content to load if needed, or just grab content
            # We might want to get specific elements, but for now let's get the full body text
            # or maybe innerHTML and convert to markdown?
            # For simplicity, let's get innerText first.
            content = await page.inner_text("body")
            # Also get HTML just in case we need to parse links
            html = await page.content()
        except Exception as e:
            logger.error(f"Error scraping {url}: {e}")
            content = ""
            html = ""
        finally:
            await browser.close()
    
    return content, html

async def execute_code(script: str) -> str:
    """
    Executes a Python script in a subprocess.
    Returns the stdout and stderr.
    """
    logger.info("Executing Python script...")
    # Security note: This is running code directly. In production, this should be sandboxed.
    # For this project, we assume it's running in a container or controlled environment.
    
    try:
        # Write script to a temporary file
        with open("temp_script.py", "w") as f:
            f.write(script)
        
        result = subprocess.run(
            [sys.executable, "temp_script.py"],
            capture_output=True,
            text=True,
            timeout=30 # 30 seconds timeout
        )
        output = result.stdout
        if result.stderr:
            output += f"\nSTDERR:\n{result.stderr}"
        
        return output
    except subprocess.TimeoutExpired:
        return "Error: Execution timed out."
    except Exception as e:
        return f"Error executing code: {e}"
    finally:
        if os.path.exists("temp_script.py"):
            os.remove("temp_script.py")

async def download_file(url: str, filename: str = None) -> str:
    """
    Downloads a file from a URL.
    """
    logger.info(f"Downloading file from {url}")
    async with httpx.AsyncClient() as client:
        resp = await client.get(url)
        resp.raise_for_status()
        
        if not filename:
            filename = url.split("/")[-1]
        
        # Save to a 'downloads' directory
        os.makedirs("downloads", exist_ok=True)
        filepath = os.path.join("downloads", filename)
        
        with open(filepath, "wb") as f:
            f.write(resp.content)
            
        return filepath

async def submit_answer(url: str, answer: Any, email: str, secret: str) -> Dict:
    """
    Submits the answer to the submission URL.
    """
    logger.info(f"Submitting answer to {url}")
    payload = {
        "email": email,
        "secret": secret,
        "answer": answer
    }
    
    async with httpx.AsyncClient() as client:
        resp = await client.post(url, json=payload)
        # We don't raise for status immediately because we want to parse the response
        # even if it's a 400/403 to see the reason.
        try:
            return resp.json()
        except:
            return {"error": f"Failed to parse JSON. Status: {resp.status_code}, Body: {resp.text}"}
