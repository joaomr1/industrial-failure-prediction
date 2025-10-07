
# Industrial Failure Prediction (MVP)

This project predicts potential equipment failures from sensor data, inspired by real-world industrial monitoring.

## Why this project?
- Demonstrates practical ML for **predictive maintenance** aligned to automotive/industrial context.
- Clear end-to-end flow: data → EDA → features → model → **Streamlit app**.

## Tech stack
- Python, Pandas, NumPy, scikit-learn
- XGBoost (optional), Matplotlib
- Streamlit (simple demo app)

## Project structure
```
.
├── app/                    # Streamlit app
├── data/
│   ├── raw/                # raw CSVs (add here)
│   └── processed/          # cleaned data
├── models/                 # saved models (.pkl)
├── notebooks/              # EDA + training
├── reports/figures/        # charts
└── requirements.txt
```

## Quickstart

```bash
# create and activate venv (Windows PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# or Linux/Mac
python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

### Run Streamlit app
```bash
streamlit run app/app.py
```

## Workflow
1. Put your dataset in `data/raw/` (e.g., `sensors.csv`).
2. Run `notebooks/EDA.ipynb` to understand data.
3. Run `notebooks/model_training.ipynb` to train and save a model in `models/model.pkl`.
4. Launch the Streamlit app to make predictions.

## TODO (Day 1)
- [ ] Upload dataset to `data/raw/`
- [ ] Finish environment setup
- [ ] First commit & push to GitHub
