# machine-learning-energy-calculator
# Machine Learning Energy and Cost Calculator

A beginner-friendly Python project that measures and compares the execution time, estimated energy consumption, and carbon emissions of machine learning models.

**Handbook reference:** MP-12.5 — Carbon and Cost Accounting for the Model Lifecycle, Sanjivani University Mini Project Handbook 2026–27.

## 1. Introduction

Machine learning models need computing power to train and make predictions. This project studies the resources used by different machine learning models.

The application runs selected models on the same dataset and records their execution time and, where supported by the measurement tool, estimated energy consumption and carbon emissions. It then compares the results using simple tables and graphs.

The goal is to understand that model performance is not the only important factor. Computing cost and efficiency also matter.

## 2. Problem statement

Build a Python-based tool that compares the execution time, estimated energy consumption, and carbon emissions of selected machine learning models trained on the same dataset.

## 3. Objectives

- Learn how to train basic machine learning models.
- Measure model training time.
- Estimate energy consumption and carbon emissions using CodeCarbon where supported.
- Compare two or more models using the same dataset and data split.
- Display the comparison in tables and graphs.
- Identify which model provides a better balance between predictive performance and resource use.

## 4. Models used

Start with these two beginner-friendly models:

1. **Logistic Regression**
2. **Random Forest Classifier**

Both models will use the same dataset and the same train/test split to make the comparison fair.

## 5. Dataset

Use the **Breast Cancer Wisconsin dataset** available directly through scikit-learn.

This dataset contains numerical measurements of cell nuclei and labels for two classes. It is suitable for a small classification demonstration.

The dataset can be loaded directly in Python, so a separate download is not required.

Note: This is a public educational dataset. The project is a programming exercise, not a medical diagnostic tool.

## 6. Technology stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| scikit-learn | Dataset and machine learning models |
| CodeCarbon | Estimate energy and carbon emissions |
| pandas | Store and compare results |
| matplotlib | Create graphs |
| time | Measure execution duration |
| Jupyter Notebook / Google Colab | Run the experiment |

## 7. How the project works

```text
Load the dataset
       |
       v
Split into training and testing data
       |
       v
Run Logistic Regression
       |
       v
Record time, energy and emissions
       |
       v
Run Random Forest
       |
       v
Record time, energy and emissions
       |
       v
Compare model accuracy and resource use
       |
       v
Display tables and graphs
```

## 8. Implementation steps

### Step 1: Install the libraries

```bash
pip install scikit-learn codecarbon pandas matplotlib
```

### Step 2: Load the dataset

Use `load_breast_cancer()` from scikit-learn. Split the data into training and testing sets using `train_test_split()`.

### Step 3: Train the models

Train Logistic Regression and Random Forest using the same training data.

### Step 4: Measure resource use

Use Python's `time` module to record training duration. Use CodeCarbon's `EmissionsTracker` to estimate energy and carbon emissions where the hardware and environment support measurement.

For a fair comparison, run each model under the same conditions. Record the hardware and measurement settings.

### Step 5: Evaluate the models

Use the test data to calculate accuracy. Do not use the test data to train or tune the models.

### Step 6: Compare the results

Create a pandas table and matplotlib graphs to compare:
- Accuracy
- Training time
- Estimated energy consumption
- Estimated carbon emissions

## 9. Example results table

The following is a blank template. Fill it with actual measurements after running the project.

| Model | Accuracy | Training time (seconds) | Energy (kWh) | Emissions (kg CO2e) |
|---|---:|---:|---:|---:|
| Logistic Regression | TBD | TBD | TBD | TBD |
| Random Forest | TBD | TBD | TBD | TBD |

Energy and emissions measurements can be very small and may be below the tool's measurement resolution. If a value is unavailable or unreliable, report that limitation instead of inventing a number.

## 10. Project folder structure

```text
machine-learning-energy-calculator/
│
├── README.md
├── requirements.txt
├── main.py
├── results/
│   └── model_comparison.csv
├── graphs/
│   └── comparison.png
└── docs/
    └── project_details.md
```

## 11. How to run

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/machine-learning-energy-calculator.git
```

Move into the project folder:

```bash
cd machine-learning-energy-calculator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

Replace `YOUR-USERNAME` with your GitHub username after creating the repository.

## 12. Expected output

After running the program, it should:

- Train both machine learning models.
- Display the accuracy of each model.
- Display training time.
- Display estimated energy and emissions when measurable.
- Save a CSV file containing the comparison.
- Generate graphs comparing the models.

## 13. Future improvements

- Add more machine learning algorithms.
- Compare different datasets.
- Measure prediction time as well as training time.
- Add a simple Streamlit dashboard.
- Compare resource usage across different hardware.
- Add estimated electricity cost using a clearly documented electricity tariff.

## 14. Limitations

- Energy and emissions estimates depend on hardware and measurement support.
- Small experiments may be too short for precise energy measurement.
- Results can change depending on the computer and background processes.
- The project compares resource use for the selected dataset and settings only. It does not establish that one model is always more efficient.

## 15. Conclusion

The Machine Learning Energy and Cost Calculator demonstrates how machine learning models can be compared not only by their predictive performance but also by their resource consumption. It provides a simple introduction to efficient and responsible machine learning development.

## 16. Project status

**Status: Initial project documentation.**

The implementation and experimental results should be added after the code has been written and executed. No performance or emissions results are claimed yet.

## 17. Author

- Name: Add your name
- Course: AI & Data Science
- University: Sanjivani University
- GitHub: Add your repository link
