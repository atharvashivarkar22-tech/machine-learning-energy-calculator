"""Compare basic ML models by accuracy, training time, and estimated energy."""

from pathlib import Path
import time

import matplotlib.pyplot as plt
import pandas as pd
from codecarbon import EmissionsTracker
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


RESULTS_DIR = Path("results")
RESULTS_DIR.mkdir(exist_ok=True)


def train_and_measure(model_name, model, X_train, X_test, y_train, y_test):
    """Train one model and collect time, accuracy, and CodeCarbon estimates."""
    safe_name = model_name.lower().replace(" ", "_")
    emissions_file = f"{safe_name}_emissions.csv"

    tracker = EmissionsTracker(
        project_name=safe_name,
        output_dir=str(RESULTS_DIR),
        output_file=emissions_file,
        save_to_file=True,
        measure_power_secs=1,
        log_level="error",
    )

    start_time = time.perf_counter()
    tracker.start()
    try:
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)
    finally:
        emissions_kg = tracker.stop()
    elapsed = time.perf_counter() - start_time

    accuracy = accuracy_score(y_test, predictions)
    emissions_path = RESULTS_DIR / emissions_file
    energy_kwh = None

    if emissions_path.exists():
        try:
            emissions_data = pd.read_csv(emissions_path)
            if not emissions_data.empty and "energy_consumed" in emissions_data.columns:
                energy_kwh = pd.to_numeric(
                    emissions_data.iloc[-1]["energy_consumed"], errors="coerce"
                )
                if pd.isna(energy_kwh):
                    energy_kwh = None
        except (OSError, pd.errors.ParserError):
            energy_kwh = None

    return {
        "Model": model_name,
        "Accuracy": accuracy,
        "Training Time (seconds)": elapsed,
        "Energy Consumption (kWh)": energy_kwh,
        "Carbon Emissions (kg CO2e)": emissions_kg,
    }


def main():
    print("Loading Breast Cancer Wisconsin dataset...")
    dataset = load_breast_cancer()
    X_train, X_test, y_train, y_test = train_test_split(
        dataset.data,
        dataset.target,
        test_size=0.2,
        random_state=42,
        stratify=dataset.target,
    )

    models = {
        "Logistic Regression": make_pipeline(
            StandardScaler(), LogisticRegression(max_iter=5000)
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=100, random_state=42, n_jobs=1
        ),
    }

    all_results = []
    for name, model in models.items():
        print(f"\nTraining and measuring: {name}")
        result = train_and_measure(
            name, model, X_train, X_test, y_train, y_test
        )
        all_results.append(result)
        print(f"Accuracy: {result['Accuracy']:.2%}")
        print(f"Training time: {result['Training Time (seconds)']:.4f} seconds")
        print(f"Energy: {result['Energy Consumption (kWh)']}")
        print(f"Carbon emissions: {result['Carbon Emissions (kg CO2e)']}")

    results_df = pd.DataFrame(all_results)
    csv_path = RESULTS_DIR / "model_comparison.csv"
    results_df.to_csv(csv_path, index=False)

    print("\n========== MODEL COMPARISON ==========")
    print(results_df.to_string(index=False))
    print(f"\nComparison table saved to: {csv_path}")

    # Save a training-time chart.
    plt.figure(figsize=(8, 5))
    plt.bar(results_df["Model"], results_df["Training Time (seconds)"])
    plt.title("Training Time Comparison")
    plt.xlabel("Model")
    plt.ylabel("Training time (seconds)")
    plt.tight_layout()
    time_chart = RESULTS_DIR / "training_time_comparison.png"
    plt.savefig(time_chart, dpi=150)
    plt.close()

    # Save an energy chart only if measurements are available.
    energy_values = pd.to_numeric(
        results_df["Energy Consumption (kWh)"], errors="coerce"
    )
    if energy_values.notna().any():
        plt.figure(figsize=(8, 5))
        plt.bar(results_df["Model"], energy_values)
        plt.title("Estimated Energy Consumption")
        plt.xlabel("Model")
        plt.ylabel("Energy (kWh)")
        plt.tight_layout()
        energy_chart = RESULTS_DIR / "energy_comparison.png"
        plt.savefig(energy_chart, dpi=150)
        plt.close()
        print(f"Energy chart saved to: {energy_chart}")
    else:
        print("Energy chart skipped because no usable energy readings were recorded.")

    print(f"Training-time chart saved to: {time_chart}")
    print("\nProject run completed.")
    print("Note: CodeCarbon values are estimates and may be unavailable for very short runs.")


if __name__ == "__main__":
    main()
