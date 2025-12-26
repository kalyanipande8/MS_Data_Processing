import pandas as pd
import matplotlib.pyplot as plt

def generate_summary_stats(df):
    """
    Generate summary statistics for the processed data.
    
    Args:
        df (pd.DataFrame): Processed dataframe.
        
    Returns:
        pd.DataFrame: Summary stats.
    """
    return df.describe()

def calculate_protein_abundance(df):
    """
    Calculate total abundance per protein.
    
    Args:
        df (pd.DataFrame): Dataframe with 'protein_id' and 'normalized_intensity'.
        
    Returns:
        pd.DataFrame: Abundance table.
    """
    return df.groupby('protein_id')['normalized_intensity'].sum().reset_index()

def plot_abundance_distribution(abundance_df, output_path=None):
    """
    Plot the distribution of protein abundances.
    """
    plt.figure(figsize=(10, 6))
    plt.hist(abundance_df['normalized_intensity'], bins=20)
    plt.title('Protein Abundance Distribution')
    plt.xlabel('Total Normalized Intensity')
    plt.ylabel('Frequency')
    
    if output_path:
        plt.savefig(output_path)
    else:
        plt.show()
