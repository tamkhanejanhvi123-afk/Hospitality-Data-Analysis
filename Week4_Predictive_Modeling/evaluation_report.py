import pandas as pd

# Model evaluation results
results = {
    "Model": [
        "Original Random Forest",
        "Previous Day",
        "Previous Week",
        "Seven Day Average",
        "Improved Random Forest"
    ],
    "MAE": [
        13.26,
        18.94,
        18.97,
        15.27,
        13.07
    ],
    "RMSE": [
        17.92,
        24.07,
        24.32,
        19.09,
        17.45
    ],
    "R2 Score": [
        -0.0266,
        -0.8525,
        -0.8901,
        -0.1651,
        0.0143
    ]
}

df = pd.DataFrame(results)

print("FINAL MODEL EVALUATION")
print(df.to_string(index=False))

# Save report
df.to_csv(
    "output/final_model_evaluation.csv",
    index=False
)

print("Evaluation report saved successfully!")
