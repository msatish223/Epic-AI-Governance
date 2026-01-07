import pandas as pd
import os
import numpy as np
from datetime import datetime, timedelta

def create_simulated_data(num_rows=5000):
    print(f"Step 1: Generating {num_rows} simulated patients...")
    data = {
        'patient_id': range(1000, 1000 + num_rows),
        'encounter_id': range(50000, 50000 + num_rows),
        'age_group': np.random.choice(['18-30', '31-44', '45-60', '70+'], num_rows),
        'gender': np.random.choice(['F', 'M'], num_rows),
        'model_score': np.random.beta(2, 5, num_rows), 
        'sepsis_event': [0] * num_rows,
        'prediction_time': [datetime.now() - timedelta(minutes=i) for i in range(num_rows)]
    }
    df = pd.DataFrame(data)
    df.loc[df['model_score'] > 0.7, 'sepsis_event'] = np.random.choice([0, 1], size=len(df[df['model_score'] > 0.7]), p=[0.3, 0.7])

    print("Step 2: Saving CSV files...")
    os.makedirs('data/synthetic', exist_ok=True)
    # Saving as CSV to bypass PyArrow errors
    df.to_csv('data/synthetic/synthetic_sepsis_data.csv', index=False)
    print("--- SUCCESS: CSV created at data/synthetic/synthetic_sepsis_data.csv ---")

if __name__ == "__main__":
    create_simulated_data()