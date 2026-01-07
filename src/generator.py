import pandas as pd
import os
import numpy as np

def create_simulated_data(num_rows=5000):
    # (Data generation logic remains the same)
    data = { ... } 
    df = pd.DataFrame(data)

    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    target_dir = os.path.join(base_path, 'data', 'synthetic')
    os.makedirs(target_dir, exist_ok=True)
    
    # Save BOTH formats to prevent environment errors
    df.to_csv(os.path.join(target_dir, 'synthetic_sepsis_data.csv'), index=False)
    try:
        df.to_parquet(os.path.join(target_dir, 'synthetic_sepsis_data.parquet'), index=False)
    except:
        print("Note: Parquet engine failed, but CSV was saved successfully.")
        
    print(f"--- SUCCESS: Governance data refreshed ---")

if __name__ == "__main__":
    create_simulated_data()