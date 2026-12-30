# Machine Learning Energy and Cost Calculator

A beginner-friendly Python project that compares two machine learning models by their accuracy, training time, estimated energy consumption, and estimated carbon emissions.

**Handbook reference:** MP-12.5 — Carbon and Cost Accounting for the Model Lifecycle, Sanjivani University Mini Project Handbook 2026–27.

## Project overview

This project trains Logistic Regression and Random Forest classifiers on the same Breast Cancer Wisconsin dataset. It measures elapsed training-and-prediction time, evaluates accuracy, and uses CodeCarbon to estimate energy consumption and carbon emissions where the computer supports measurement.

> This is an educational programming project, not a medical diagnostic tool. CodeCarbon values are estimates, not laboratory-grade measurements. Very short runs may produce tiny or unavailable readings.

## Objectives

- Train and evaluate two basic machine learning models.
- Compare their accuracy using the same train/test split.
- Measure elapsed execution time.
- Estimate energy use and carbon emissions with CodeCarbon.
- Save results in CSV format and generate comparison charts.

## Models

1. Logistic Regression
2. Random Forest Classifier

## Dataset

The project uses the Breast Cancer Wisconsin dataset built into scikit-learn. It is loaded automatically, so no separate dataset download is required.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| scikit-learn | Dataset, model training, and accuracy evaluation |
| CodeCarbon | Estimated energy and carbon emissions |
| pandas | Results table and CSV output |
| matplotlib | Comparison charts |

## Project structure

```text
machine-learning-energy-calculator/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── results/
    └── .gitkeep
```

After running the program, generated CSV files and charts will also appear in `results/`.

## Installation and usage

### 1. Install Python

Install Python 3.9 or later from https://www.python.org/downloads/.

### 2. Download or clone this repository

```bash
git clone https://github.com/YOUR-USERNAME/machine-learning-energy-calculator.git
cd machine-learning-energy-calculator
```

Alternatively, download the ZIP from GitHub and extract it.

### 3. Create and activate a virtual environment (recommended)

Windows Command Prompt:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the program

```bash
python main.py
```

The first run may take a little longer while libraries initialize. CodeCarbon may need access to local system information to estimate energy use.

## Output files

The program saves its output in the `results/` directory:

- `model_comparison.csv` — combined accuracy, time, energy, and emissions results.
- `logistic_regression_emissions.csv` — CodeCarbon measurement output for Logistic Regression.
- `random_forest_emissions.csv` — CodeCarbon measurement output for Random Forest.
- `training_time_comparison.png` — chart comparing elapsed time.
- `energy_comparison.png` — chart created when usable energy readings are available.

## Results

Run the program and use the actual values in `results/model_comparison.csv`. Do not copy invented or example measurements into your report. Results can vary by computer, operating system, background activity, and measurement support.

| Model | Accuracy | Training time (seconds) | Energy (kWh) | Carbon emissions (kg CO2e) |
|---|---:|---:|---:|---:|
| Logistic Regression | Fill after running | Fill after running | Fill after running | Fill after running |
| Random Forest | Fill after running | Fill after running | Fill after running | Fill after running |

## Limitations

- Energy and emissions are estimates and depend on hardware and measurement support.
- These experiments are short, so energy readings may be very small or unavailable.
- Results may vary between runs and computers.
- The results apply only to the selected dataset, models, and settings; they do not prove that one model is always more efficient.

## Future improvements

- Add more machine learning algorithms.
- Compare additional datasets.
- Measure prediction time separately.
- Add a dashboard to explore results.
- Record hardware and software details alongside each experiment.

## Author

- Name: Add your name
- Course: Add your course
- University: Sanjivani University
- GitHub: Add your repository URL
