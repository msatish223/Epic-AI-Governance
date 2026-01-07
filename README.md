# Epic AI Governance Framework: Sepsis Model Pipeline

## 🏥 Project Vision
This project establishes a standardized, end-to-end sandbox for the governance and clinical evaluation of AI models. It is designed to mimic the lifecycle of a model within a hospital ecosystem (like Epic Systems), ensuring that model accuracy, safety, and equity are audited before and after clinical deployment.

The framework uses high-fidelity synthetic data to simulate real-world clinical scenarios without risking Protected Health Information (PHI).

## 📂 Project Structure
I have organized this repository according to professional healthcare IT standards to maintain a clear separation between raw data, processing logic, and final reporting:

* **`data/`**: Contains raw seeds (`raw/`) and the final simulated population of 5,000 patients (`synthetic/`).
* **`src/`**: Houses the core Python logic (`generator.py`) used to build the high-fidelity patient population.
* **`notebooks/`**: 
    * `02_profile_data.ipynb`: Automated data health audits and integrity profiling.
    * `03_model_evaluation.ipynb`: The main governance dashboard featuring AUC-ROC analysis and fairness audits.
* **`reports/`**: Audit-ready CSV exports of data health and model performance for clinical committee review.
* **`config/`**: Centralized governance thresholds and model monitoring parameters.

## ⚙️ Key Technical Accomplishments
### 1. Robust Data Engineering
* **Multi-Format Pipeline**: I implemented a flexible data pipeline that generates both Parquet and CSV files. This ensures the framework remains functional even when specific data engines (like PyArrow) face environment conflicts.
* **Absolute Path Mapping**: To ensure portability, I used advanced path logic (`os.path`) so that these tools can be deployed on any hospital workstation or server without path-breakage.

### 2. Clinical Safety Guardrails (The "Kill Switch")
* **AUC-ROC Monitoring**: I established a gold-standard performance monitoring system.
* **Governance Thresholds**: I defined a strict **0.70 AUC** safety floor. If the model's accuracy drops below this point, the system automatically triggers a "Critical Fail" status, flagging the model for immediate clinical deactivation.

### 3. Equity & Fairness Auditing
* **Demographic Bias Detection**: I built an automated equity audit that splits performance by sub-groups (e.g., Age 70+ vs. Younger populations) to identify and mitigate bias before it impacts patient care.
* **Champion vs. Challenger**: I designed a head-to-head comparison dashboard to evaluate existing models against newer candidates (like those from Hugging Face).

## 🚀 Current Model Status
* **Validation Population**: 5,000 Synthetic Patients
* **Performance (AUC)**: 0.9984 (Validated)
* **Governance Status**: 🟢 HEALTHY
* **Equity Audit**: 🟢 PASS