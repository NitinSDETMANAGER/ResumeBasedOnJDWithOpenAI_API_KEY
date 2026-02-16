import csv
import pandas as pd
import os
from typing import List, Dict, Optional

class FileLoader:
    @staticmethod
    def load_csv(file_path: str) -> List[Dict[str, str]]:
        """
        Loads a CSV file and returns a list of dictionaries.
        
        Args:
            file_path (str): Path to the CSV file.
            
        Returns:
            List[Dict[str, str]]: List of rows as dictionaries.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"CSV file not found at: {file_path}")
            
        try:
            df = pd.read_csv(file_path)
            # Ensure 'url' column exists or handle it dynamically
            processed_data = df.to_dict(orient='records')
            return processed_data
        except Exception as e:
            raise Exception(f"Error reading CSV file: {str(e)}")

    @staticmethod
    def load_text_file(file_path: str) -> str:
        """
        Reads the content of a text file.
        
        Args:
            file_path (str): Path to the text file.
            
        Returns:
            str: Content of the file.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found at: {file_path}")
            
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            raise Exception(f"Error reading text file: {str(e)}")
