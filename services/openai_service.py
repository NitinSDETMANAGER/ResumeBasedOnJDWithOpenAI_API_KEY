import os
from openai import OpenAI
from utils.logger import setup_logger
from prompts.tailoring_prompts import RESUME_TAILORING_SYSTEM_PROMPT, RESUME_TAILORING_USER_PROMPT_TEMPLATE

logger = setup_logger(__name__)

class OpenAIService:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable is not set.")
        self.client = OpenAI(api_key=api_key)
        self.model = os.getenv("Model_Name", "gpt-4-turbo-preview")

    def generate_tailored_resume(self, master_resume: str, job_description: str) -> str:
        """
        Sends the master resume and job description to OpenAI to generate a tailored resume.
        """
        try:
            logger.info("Sending request to OpenAI...")
            
            prompt = RESUME_TAILORING_USER_PROMPT_TEMPLATE.format(
                master_resume=master_resume,
                job_description=job_description
            )
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": RESUME_TAILORING_SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
            )
            
            content = response.choices[0].message.content
            logger.info("Successfully generated tailored content.")
            return content
            
        except Exception as e:
            logger.error(f"OpenAI API error: {e}")
            raise
