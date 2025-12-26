import pandas as pd
import numpy as np

def normalize_intensities(df, method='total_ion_current'):
    """
    Normalize intensity values in the dataframe.
    
    Args:
        df (pd.DataFrame): Input dataframe with 'intensity' column.
        method (str): Normalization method.
        
    Returns:
        pd.DataFrame: Normalized dataframe.
    """
    df_copy = df.copy()
    if method == 'total_ion_current':
        total_intensity = df_copy['intensity'].sum()
        df_copy['normalized_intensity'] = df_copy['intensity'] / total_intensity
    elif method == 'median':
        median_intensity = df_copy['intensity'].median()
        df_copy['normalized_intensity'] = df_copy['intensity'] / median_intensity
    
    return df_copy

def filter_noise(df, threshold=1000):
    """
    Filter out peaks below a certain intensity threshold.
    
    Args:
        df (pd.DataFrame): Input dataframe.
        threshold (float): Intensity threshold.
        
    Returns:
        pd.DataFrame: Filtered dataframe.
    """
    return df[df['intensity'] > threshold].copy()

def identify_proteins(df, database_path=None):
    """
    Simulate protein identification.
    
    Args:
        df (pd.DataFrame): Input dataframe with m/z values.
        database_path (str): Path to protein database (fasta).
        
    Returns:
        pd.DataFrame: Dataframe with identified proteins.
    """
    # Simulation: Assign random protein IDs based on m/z ranges
    df_copy = df.copy()
    df_copy['protein_id'] = df_copy['mz'].apply(lambda x: f"PROT_{int(x) % 100:03d}")
    return df_copy
