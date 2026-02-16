import os
from docx import Document
from docx.shared import Pt
from utils.logger import setup_logger

logger = setup_logger(__name__)

class DocumentService:
    def __init__(self, output_dir: str = "output"):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def save_resume(self, content: str, company_name: str):
        """
        Saves the generated content to a .docx file.
        """
        try:
            logger.info(f"Saving resume for {company_name}...")
            
            doc = Document()
            
            # Basic styling - adds the raw content text to the document
            # In a real production app, you might want to parse Markdown or structure the text 
            # to apply specific styles (Headers, Bullet points) more granularly.
            
            for line in content.split('\n'):
                line = line.strip()
                if not line:
                    continue
                    
                # Simple heuristic for headers (assuming markdown-like output from GPT)
                if line.startswith('###') or line.startswith('**') and line.endswith('**'):
                    clean_line = line.replace('#', '').replace('*', '').strip()
                    p = doc.add_heading(clean_line, level=2)
                elif line.startswith('- '):
                    p = doc.add_paragraph(line[2:], style='List Bullet')
                else:
                    p = doc.add_paragraph(line)
            
            # Clean company name for filename
            clean_company = "".join(x for x in company_name if x.isalnum() or x in (' ', '-', '_')).strip()
            filename = f"Tailored_Resume_{clean_company}.docx"
            file_path = os.path.join(self.output_dir, filename)
            
            doc.save(file_path)
            logger.info(f"Resume saved successfully at: {file_path}")
            return file_path
            
        except Exception as e:
            logger.error(f"Error saving document: {e}")
            raise
