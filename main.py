import os
import sys
from dotenv import load_dotenv
from services.scraper_service import ScraperService
from services.openai_service import OpenAIService
from services.document_service import DocumentService
from utils.file_loader import FileLoader
from utils.logger import setup_logger

# Load environment variables
load_dotenv()

# Setup Logger
logger = setup_logger("ResumeTailor")

def main():
    logger.info("Starting Resume Tailoring System")
    
    # Configuration
    INPUT_CSV = "input/jobs.csv"
    MASTER_RESUME_PATH = "input/master_resume.txt"
    OUTPUT_DIR = "output"
    
    # Check inputs
    if not os.path.exists(INPUT_CSV):
        logger.error(f"Input CSV not found at {INPUT_CSV}. Please create it.")
        sys.exit(1)
        
    if not os.path.exists(MASTER_RESUME_PATH):
        logger.error(f"Master resume not found at {MASTER_RESUME_PATH}. Please create it.")
        sys.exit(1)

    # Initialize Services
    try:
        scraper = ScraperService()
        openai_service = OpenAIService()
        doc_service = DocumentService(output_dir=OUTPUT_DIR)
    except Exception as e:
        logger.critical(f"Failed to initialize services: {e}")
        sys.exit(1)
        
    # Load Data
    try:
        jobs = FileLoader.load_csv(INPUT_CSV)
        master_resume = FileLoader.load_text_file(MASTER_RESUME_PATH)
        logger.info(f"Loaded {len(jobs)} jobs and master resume.")
    except Exception as e:
        logger.critical(e)
        sys.exit(1)

    # Process Jobs
    for job in jobs:
        url = job.get('url')
        company = job.get('company', 'Unknown_Company')
        
        if not url:
            logger.warning(f"Skipping job for {company} due to missing URL.")
            continue
            
        logger.info(f"Processing job for: {company}")
        
        try:
            # 1. Fetch Job Description
            logger.info("Step 1: Fetching Job Description...")
            job_description = scraper.fetch_job_description(url)
            
            # 2. Tailor Resume
            logger.info("Step 2: Tailoring Resume with AI...")
            tailored_content = openai_service.generate_tailored_resume(master_resume, job_description)
            
            # 3. Save Document
            logger.info("Step 3: Saving Document...")
            doc_path = doc_service.save_resume(tailored_content, company)
            
            logger.info(f"Completed processing for {company}. Saved to {doc_path}")
            
        except Exception as e:
            logger.error(f"Failed to process job for {company}: {e}")
            continue

    logger.info("All jobs processed.")

if __name__ == "__main__":
    main()
