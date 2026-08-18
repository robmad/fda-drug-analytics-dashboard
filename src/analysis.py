"""
Analysis functions for FDA Drug Approvals data.
Includes functions for computing trends, summaries, and insights.
"""

import pandas as pd
from datetime import datetime


def parse_fda_date(date_str: str) -> pd.Timestamp:
    """
    Parse FDA date format (YYYYMMDD) to pandas Timestamp.
    
    Args:
        date_str: Date string in YYYYMMDD format
        
    Returns:
        pd.Timestamp object
    """
    if pd.isna(date_str) or not date_str:
        return None
    
    try:
        return pd.to_datetime(str(date_str), format='%Y%m%d')
    except:
        return None


def approval_trends(applications_df: pd.DataFrame, review_df: pd.DataFrame = None) -> pd.DataFrame:
    """
    Calculate approval trends over time.
    
    Args:
        applications_df: Applications dataframe
        review_df: Optional reviews dataframe for detailed analysis
        
    Returns:
        DataFrame with approval counts by year
    """
    # Convert approval date to datetime
    if 'approval_date' not in applications_df.columns:
        # Check for similar column names
        date_cols = [col for col in applications_df.columns if 'date' in col.lower() and 'approval' in col.lower()]
        if not date_cols:
            raise ValueError("No approval date column found")
        date_col = date_cols[0]
    else:
        date_col = 'approval_date'
    
    # Parse dates
    applications_df = applications_df.copy()
    applications_df['approval_datetime'] = applications_df[date_col].apply(parse_fda_date)
    applications_df = applications_df.dropna(subset=['approval_datetime'])
    
    # Extract year and count
    applications_df['year'] = applications_df['approval_datetime'].dt.year
    trends = applications_df.groupby('year').size().reset_index(name='approvals')
    
    return trends.sort_values('year')


def top_manufacturers(products_df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """
    Get top manufacturers by number of approved products.
    
    Args:
        products_df: Products dataframe
        n: Number of top manufacturers to return
        
    Returns:
        DataFrame with top manufacturers and their approval counts
    """
    if 'applicant_name' not in products_df.columns:
        # Try alternative column names
        applicant_cols = [col for col in products_df.columns if 'applicant' in col.lower() or 'company' in col.lower()]
        if not applicant_cols:
            raise ValueError("No applicant/manufacturer column found")
        applicant_col = applicant_cols[0]
    else:
        applicant_col = 'applicant_name'
    
    top = products_df[applicant_col].value_counts().head(n).reset_index()
    top.columns = ['manufacturer', 'product_count']
    
    return top


def therapeutic_categories(products_df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze distribution of drugs by therapeutic category.
    
    Args:
        products_df: Products dataframe
        
    Returns:
        DataFrame with therapeutic categories and counts
    """
    # Look for therapeutic category column
    category_cols = [col for col in products_df.columns if 'therapeutic' in col.lower() or 'form' in col.lower()]
    if not category_cols:
        raise ValueError("No therapeutic category column found")
    
    category_col = category_cols[0]
    distribution = products_df[category_col].value_counts().reset_index()
    distribution.columns = ['category', 'count']
    
    return distribution


def approval_pathway_distribution(applications_df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze distribution of approval pathways.
    
    Args:
        applications_df: Applications dataframe
        
    Returns:
        DataFrame with pathway types and counts
    """
    pathway_cols = [col for col in applications_df.columns if 'pathway' in col.lower() or 'type' in col.lower()]
    if not pathway_cols:
        raise ValueError("No approval pathway column found")
    
    pathway_col = pathway_cols[0]
    distribution = applications_df[pathway_col].value_counts().reset_index()
    distribution.columns = ['pathway', 'count']
    
    return distribution


def summary_stats(applications_df: pd.DataFrame) -> dict:
    """
    Generate summary statistics for the dataset.
    
    Args:
        applications_df: Applications dataframe
        
    Returns:
        Dictionary with key statistics
    """
    stats = {
        'total_applications': len(applications_df),
        'unique_products': applications_df['drug_name'].nunique() if 'drug_name' in applications_df.columns else 'N/A',
        'date_range_start': 'TBD',  # Will populate after date parsing
        'date_range_end': 'TBD',
    }
    
    return stats


if __name__ == "__main__":
    print("Analysis module loaded successfully!")