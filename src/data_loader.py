"""
Data loader for FDA Drug Approvals dataset.
Handles downloading and parsing FDA data files.
"""

import pandas as pd
import os
from pathlib import Path


class FDADataLoader:
    """Load and parse FDA Drugs@FDA data files."""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.raw_dir = self.data_dir / "raw"
        self.processed_dir = self.data_dir / "processed"
        
        # Create directories if they don't exist
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.processed_dir.mkdir(parents=True, exist_ok=True)
    
    def load_applications(self) -> pd.DataFrame:
        """Load applications data from APPLICATIONS.txt"""
        file_path = self.raw_dir / "APPLICATIONS.txt"
        if not file_path.exists():
            raise FileNotFoundError(f"APPLICATIONS.txt not found in {self.raw_dir}")
        
        # FDA files are tab-delimited
        df = pd.read_csv(file_path, sep='\t')
        return df
    
    def load_products(self) -> pd.DataFrame:
        """Load products data from PRODUCTS.txt"""
        file_path = self.raw_dir / "PRODUCTS.txt"
        if not file_path.exists():
            raise FileNotFoundError(f"PRODUCTS.txt not found in {self.raw_dir}")
        
        df = pd.read_csv(file_path, sep='\t')
        return df
    
    def load_submissions(self) -> pd.DataFrame:
        """Load submissions data from SUBMISSIONS.txt"""
        file_path = self.raw_dir / "SUBMISSIONS.txt"
        if not file_path.exists():
            raise FileNotFoundError(f"SUBMISSIONS.txt not found in {self.raw_dir}")
        
        df = pd.read_csv(file_path, sep='\t')
        return df
    
    def load_reviews(self) -> pd.DataFrame:
        """Load reviews data from REVIEWS.txt"""
        file_path = self.raw_dir / "REVIEWS.txt"
        if not file_path.exists():
            raise FileNotFoundError(f"REVIEWS.txt not found in {self.raw_dir}")
        
        df = pd.read_csv(file_path, sep='\t')
        return df
    
    def load_marketing_categories(self) -> pd.DataFrame:
        """Load marketing category reference data"""
        file_path = self.raw_dir / "MARKETING_CATEGORY.txt"
        if not file_path.exists():
            raise FileNotFoundError(f"MARKETING_CATEGORY.txt not found in {self.raw_dir}")
        
        df = pd.read_csv(file_path, sep='\t')
        return df
    
    def load_all_data(self) -> dict:
        """Load all FDA data files and return as dictionary."""
        return {
            'applications': self.load_applications(),
            'products': self.load_products(),
            'submissions': self.load_submissions(),
            'reviews': self.load_reviews(),
            'marketing_categories': self.load_marketing_categories(),
        }
    
    def save_processed_data(self, df: pd.DataFrame, name: str) -> None:
        """Save processed dataframe to processed directory."""
        output_path = self.processed_dir / f"{name}.csv"
        df.to_csv(output_path, index=False)
        print(f"Saved processed data to {output_path}")


if __name__ == "__main__":
    # Quick test
    loader = FDADataLoader()
    print("FDADataLoader initialized successfully!")
    print(f"Raw data directory: {loader.raw_dir}")
    print(f"Processed data directory: {loader.processed_dir}")