import os
import logging
import json
import asyncio
import google.generativeai as genai
from app.tools import scrape_page, execute_code, download_file, submit_answer
from app.models import TaskResult

logger = logging.getLogger(__name__)

# Configure Gemini
# Note: In a real scenario, we might want to check if it's an OpenAI key or Google key.
# Given the user provided a Google key (AIza...), we use Google SDK.
API_KEY = os.getenv("AIPROXY_TOKEN")
if API_KEY:
    genai.configure(api_key=API_KEY)

class QuizAgent:
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        self.email = os.getenv("EMAIL")
        self.secret = os.getenv("SECRET")

    async def run(self, initial_url: str):
        logger.info(f"Agent starting with URL: {initial_url}")
        current_url = initial_url
        
        while current_url:
            logger.info(f"Processing URL: {current_url}")
            
            # 1. Scrape the page
            content, html = await scrape_page(current_url)
            if not content:
                logger.error("Failed to scrape page. Aborting.")
                break

            # 2. Analyze and Plan
            # We ask the LLM to understand the task and extract necessary info
            prompt = f"""
            You are an autonomous agent solving a data analysis quiz.
            Here is the content of the current quiz page:
            
            ---
            {content[:10000]} 
            ---
            
            (Content truncated if too long)
            
            Your goal is to:
            1. Understand the question.
            2. Identify any data files that need to be downloaded.
            3. Identify the submission URL.
            4. Formulate a plan to solve it.
            
            Return a JSON object with the following keys:
            - "question": The question to answer.
            - "data_files": List of URLs to download (if any).
            - "submission_url": The URL to POST the answer to (absolute URL).
            - "plan": A brief description of what to do.
            - "needs_coding": Boolean, true if python code is needed to solve it.
            """
            
            response = self.model.generate_content(prompt)
            try:
                # Clean up json block if needed
                text = response.text.strip()
                if text.startswith("```json"):
                    text = text[7:-3]
                elif text.startswith("```"):
                    text = text[3:-3]
                
                analysis = json.loads(text)
            except Exception as e:
                logger.error(f"Failed to parse LLM analysis: {e}. Response: {response.text}")
                break
                
            logger.info(f"Analysis: {analysis}")
            
            answer = None
            
            # 3. Execute Plan
            if analysis.get("needs_coding"):
                # Generate Code
                code_prompt = f"""
                Write a Python script to solve the following problem:
                Question: {analysis['question']}
                Data Files: {analysis.get('data_files')}
                
                The script should:
                1. Download the data files if needed (you can use requests or pandas directly if URLs are accessible, or assume they are local if downloaded previously. Better to use direct URLs in pandas if possible).
                2. Process the data.
                3. Print the final answer to stdout.
                
                IMPORTANT: Output ONLY the python code. No markdown formatting.
                """
                code_response = self.model.generate_content(code_prompt)
                code = code_response.text.strip()
                if code.startswith("```python"):
                    code = code[9:-3]
                elif code.startswith("```"):
                    code = code[3:-3]
                
                # Execute Code
                output = await execute_code(code)
                logger.info(f"Code Output: {output}")
                
                # Extract Answer from Output
                # We might need the LLM to interpret the output if it's messy
                answer = output.strip()
            else:
                # If no coding needed, maybe the LLM knows the answer directly?
                # Or maybe it's a simple extraction.
                # For now, let's assume we need to ask the LLM for the answer based on context
                answer_prompt = f"Based on the page content, what is the answer to: {analysis['question']}?"
                answer_resp = self.model.generate_content(answer_prompt)
                answer = answer_resp.text.strip()

            # 4. Submit Answer
            submission_url = analysis.get("submission_url")
            if not submission_url:
                # Try to find it in HTML if LLM missed it?
                # Or construct it relative to current URL?
                # For now, assume LLM got it.
                logger.error("No submission URL found.")
                break
                
            # Ensure submission URL is absolute
            if not submission_url.startswith("http"):
                # Handle relative URLs
                from urllib.parse import urljoin
                submission_url = urljoin(current_url, submission_url)

            logger.info(f"Submitting answer: {answer} to {submission_url}")
            result = await submit_answer(submission_url, answer, self.email, self.secret)
            logger.info(f"Submission Result: {result}")
            
            # 5. Handle Response
            if result.get("correct"):
                logger.info("Answer Correct!")
                next_url = result.get("url") # Sometimes it's 'next_url' or just 'url'? Context says "new 'url'"
                if next_url:
                    current_url = next_url
                    if not current_url.startswith("http"):
                         current_url = urljoin(submission_url, current_url) # Resolve relative next URL
                else:
                    logger.info("Chain complete!")
                    break
            else:
                logger.warning(f"Answer Incorrect. Reason: {result.get('reason')}")
                # TODO: Implement retry logic?
                # For now, we break to avoid infinite loops, or we could try once more.
                break

