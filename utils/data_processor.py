import pandas as pd
import os
from datetime import datetime

def load_data(file_path: str) -> pd.DataFrame:
    """
    Load data from CSV, Excel, or JSON files automatically.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    file_ext = os.path.splitext(file_path)[1].lower()
    
    if file_ext in ['.csv']:
        df = pd.read_csv(file_path)
    elif file_ext in ['.xlsx', '.xls']:
        df = pd.read_excel(file_path)
    elif file_ext == '.json':
        df = pd.read_json(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_ext}")
    
    # Basic cleaning
    df.columns = [col.strip().replace(' ', '_').lower() for col in df.columns]
    df = df.dropna(how='all')  # Remove completely empty rows
    
    print(f"✅ Loaded {len(df)} rows and {len(df.columns)} columns from {file_path}")
    return df


def get_summary(df: pd.DataFrame) -> dict:
    """Generate basic summary statistics"""
    summary = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "column_names": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "date_generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return summary


def detect_numeric_columns(df: pd.DataFrame):
    """Return list of numeric columns"""
    return df.select_dtypes(include=['number']).columns.tolist()
