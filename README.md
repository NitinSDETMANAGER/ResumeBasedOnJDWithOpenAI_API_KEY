# Resume Tailoring Automation System

A Python-based modular system to automatically tailor your resume for multiple job applications using OpenAI's GPT models.

## Features

- **Automated Web Scraping**: Fetches job descriptions directly from URLs.
- **AI-Powered Tailoring**: Uses OpenAI to rewrite your resume to match specific job requirements.
- **Document Generation**: outputs professional `.docx` files.
- **Bulk Processing**: Handles multiple job applications from a CSV file.
- **Modular Design**: Clean architecture with separate services for better maintainability.

## System Architecture

```mermaid
graph TD
    User[User] -->|Provides| Input[Input: jobs.csv, master_resume.txt]
    Input --> Main[Main Script: main.py]
    Main -->|Uses| Scraper[Scraper Service]
    Scraper -->|Fetches| JobDesc[Job Description]
    Main -->|Uses| OpenAI[OpenAI Service]
    OpenAI -->|Tailors| TailoredContent[Tailored Content]
    JobDesc --> OpenAI
    Input --> OpenAI
    Main -->|Uses| DocService[Document Service]
    TailoredContent --> DocService
    DocService -->|Generates| Output[Output: .docx Files]
```

## Project Structure

```
resume_tailor/
├── input/                  # Place your input files here
│   ├── jobs.csv            # List of jobs (columns: company, url)
│   └── master_resume.txt   # Your generic master resume content
├── output/                 # Generated resumes will be saved here
├── logs/                   # Application logs
├── services/               # Core business logic modules
│   ├── scraper_service.py  # Web scraping logic
│   ├── openai_service.py   # AI interaction logic
│   └── document_service.py # Document creation logic
├── utils/                  # Helper utilities
│   ├── logger.py           # Logging configuration
│   └── file_loader.py      # CSV and text file handlers
├── main.py                 # Application entry point
├── requirements.txt        # Dependencies
└── .env                    # Environment variables (API Keys)
```

## Setup & Installation

1.  **Clone the project** to your local machine.

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Environment Setup**:
    -   Copy `.env.example` to `.env`.
    -   Add your OpenAI API key to `.env`:
        ```
        OPENAI_API_KEY=sk-your-key-here
        ```

4.  **Prepare Input Data**:
    -   Create `input/master_resume.txt` and paste your text-based resume.
    -   Create `input/jobs.csv` with the following columns:
        ```csv
        company,url
        Google,https://careers.google.com/jobs/results/123456
        Amazon,https://www.amazon.jobs/en/jobs/123456
        ```

## Usage

Run the main script:

```bash
python main.py
```

Check the `output/` directory for your tailored resumes!

## Logs

Logs are stored in the `logs/` directory for debugging and tracking progress.
