# Travelers' Inn Revenue Optimization Pipeline

**Pipeline Author:** [MahaLakshmi]  
**Email Address:** [psmaha@gmail.com]  

---

## 1. Project Overview & Folder Structure
This repository provides an automated, production-grade machine learning classification pipeline designed to mitigate revenue leakage at Travelers' Inn. The pipeline programmatically extracts transactional data from a SQLite database (`hotel.db`), applies strict cleaning and normalization protocols to clean high-dimensional casing and typo anomalies, and handles data preparation for robust cancellation modeling.

### Submission Folder Structure
```text
├── run.sh                  # Executable entrance bash script to orchestrate the pipeline
├── requirements.txt         # Project runtime dependency constraints
├── decision_log.md          # Project development and architectural log
├── README.md                # Technical system documentation (this file)
└── src/                     # Source directory containing modular Python scripts
    ├── __init__.py          # Marks directory as an importable package
    ├── extract.py           # SQLite database interaction and verification layer
    ├── preprocess.py        # Outlier filtering, typo resolution, and stratified splitting
    ├── feature_engineering.py # Custom 48-hour operational SLA derivation & ColumnTransformer
    ├── train.py             # Classification model compilation and model fitting
    └── evaluate.py          # Operational metrics reporting and model scoring
```

---

## 2. Pipeline Execution & Parameter Tuning

### Running the Pipeline
To trigger the entire data processing, transformation, training, and scoring sequence, navigate to the repository base folder in your terminal and execute:
```bash
chmod +x run.sh
./run.sh
```
*Note: Do not manually execute dependency installations within `run.sh`; the testing architecture will automatically manage requirements resolution using your `requirements.txt` file.*

### Modifying Runtime Parameters
You can customize thresholds or configuration settings by updating variables directly within the code modules:
*   **Database Source Location:** Update the `db_path` default parameter string inside `src/extract.py`.
*   **Operational SLA Target:** Modify the conditional evaluation day threshold inside `src/feature_engineering.py` (currently set to `lead_time <= 3` days to capture the 48-72 hour operational boundary safely).
*   **Reproducibility Seed:** Modify `random_state=42` inside `src/preprocess.py` to alter partitioning constraints.

---

## 3. Logical Steps & Pipeline Flow

The execution engine passes transactional states through distinct, logical steps to ensure robust model performance:

