import os
import pandas as pd
from ingestion import load_raw_data, list_raw_files
from processing import normalize_intensities, filter_noise, identify_proteins
from analysis import calculate_protein_abundance, generate_summary_stats

def run_pipeline(input_dir, output_dir):
    """
    Run the full data processing pipeline.
    """
    print("Starting MS Data Processing Pipeline...")
    
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Ingestion
    files = list_raw_files(input_dir)
    print(f"Found {len(files)} files to process.")
    
    all_results = []
    
    for file_path in files:
        print(f"Processing {file_path}...")
        try:
            # Load
            raw_data = load_raw_data(file_path)
            
            # 2. Processing
            filtered_data = filter_noise(raw_data)
            normalized_data = normalize_intensities(filtered_data)
            identified_data = identify_proteins(normalized_data)
            
            # Add sample metadata
            identified_data['sample_id'] = os.path.basename(file_path)
            all_results.append(identified_data)
            
        except Exception as e:
            print(f"Error processing {file_path}: {e}")
            
    if not all_results:
        print("No data processed.")
        return

    # Combine all results
    full_dataset = pd.concat(all_results, ignore_index=True)
    
    # 3. Analysis
    abundance = calculate_protein_abundance(full_dataset)
    stats = generate_summary_stats(full_dataset)
    
    # Save outputs
    full_dataset.to_csv(os.path.join(output_dir, 'full_processed_data.csv'), index=False)
    abundance.to_csv(os.path.join(output_dir, 'protein_abundance.csv'), index=False)
    stats.to_csv(os.path.join(output_dir, 'summary_stats.csv'))
    
    print("Pipeline completed successfully.")
    print(f"Results saved to {output_dir}")

if __name__ == "__main__":
    # Default paths
    INPUT_DIR = os.path.join(os.path.dirname(__file__), '../data/raw')
    OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '../data/processed')
    
    run_pipeline(INPUT_DIR, OUTPUT_DIR)
