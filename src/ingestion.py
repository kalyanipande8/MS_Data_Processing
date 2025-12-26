import pandas as pd
import os

def load_raw_data(file_path):
    """
    Load raw MS data from a file.
    
    Args:
        file_path (str): Path to the raw data file.
        
    Returns:
        pd.DataFrame: Loaded data.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    # Simulating support for different formats
    if file_path.endswith('.csv'):
        return pd.read_csv(file_path)
    elif file_path.endswith('.mzML'):
        # Placeholder for mzML loading logic (e.g., using pymzml)
        print(f"Loading mzML file: {file_path}")
        return pd.DataFrame() # Return empty DF for now
    else:
        raise ValueError("Unsupported file format")

def list_raw_files(directory):
    """
    List all raw data files in a directory.
    
    Args:
        directory (str): Path to the directory.
        
    Returns:
        list: List of file paths.
    """
    return [os.path.join(directory, f) for f in os.listdir(directory) if f.endswith(('.csv', '.mzML'))]
