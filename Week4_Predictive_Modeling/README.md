# Week 4: Predictive Modeling for Hospitality Demand Forecasting

## Project Overview
This project uses historical hotel booking data to analyse and forecast daily hotel demand. It is part of the Hospitality Data Analysis internship project.

The project applies data preparation, feature engineering, data visualization, machine learning, and model evaluation techniques.

## Objective
- Prepare daily hotel demand data from historical booking records.
- Identify demand patterns and monthly trends.
- Create useful time-based features.
- Train a Random Forest Regression model.
- Compare model performance with simple baseline forecasting methods.
- Evaluate predictions using MAE, RMSE, and R².

## Dataset
The project uses the cleaned hotel booking dataset prepared during Week 3.

- Original cleaned dataset: 87,396 records and 32 columns.
- Data covers July 2015 to August 2017.
- Cancelled bookings are excluded from the daily demand calculation.
- Daily demand represents the number of non-cancelled booking records by arrival date.

**Note:** Daily booking demand is not the same as room occupancy or available room capacity.

## Project Workflow

1. **Dataset Inspection:** Check dataset shape, columns, data types, and missing values.
2. **Data Preparation:** Convert arrival dates and aggregate non-cancelled bookings by day.
3. **Data Visualization:** Create daily demand and monthly demand charts.
4. **Feature Engineering:** Create date-based features, lag features, and rolling averages.
5. **Model Training:** Train a Random Forest Regressor using a chronological train-test split.
6. **Model Comparison:** Compare the model with previous-day, previous-week, and seven-day-average baselines.
7. **Improvement:** Add a 28-day rolling average feature and train an improved model.
8. **Evaluation:** Compare results using MAE, RMSE, and R².

## Machine Learning Model

**Algorithm:** Random Forest Regression

The improved model uses:
- 200 decision trees
- Maximum tree depth of 8
- Minimum samples per leaf of 3
- Random state of 42

A chronological 80:20 train-test split is used to respect the time order of the data.

## Model Evaluation

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Original Random Forest | 13.26 | 17.92 | -0.0266 |
| Previous Day | 18.94 | 24.07 | -0.8525 |
| Previous Week | 18.97 | 24.32 | -0.8901 |
| Seven-Day Average | 15.27 | 19.09 | -0.1651 |
| Improved Random Forest | 13.07 | 17.45 | 0.0143 |

The improved model shows a modest reduction in MAE and RMSE compared with the original model. However, its R² score is close to zero, indicating that its predictive explanatory power is limited. The results should not be interpreted as highly accurate forecasting.

The original and improved models use different test periods because the improved feature dataset requires a longer historical window. Therefore, their comparison is indicative rather than a fully controlled comparison on identical dates.

## Project Files

- `check_dataset.py` – Inspects the cleaned dataset.
- `prepare_demand.py` – Creates daily demand data.
- `demand_visualization.py` – Generates demand visualizations.
- `feature_engineering.py` – Creates the original model features.
- `train_model.py` – Trains the original Random Forest model.
- `model_comparison.py` – Compares the original model with baseline methods.
- `improve_features.py` – Adds the 28-day rolling average feature.
- `train_improved_model.py` – Trains the improved model.
- `evaluation_report.py` – Creates the final model evaluation comparison.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib
- VS Code

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Python scripts in this order:

1. `check_dataset.py`
2. `prepare_demand.py`
3. `demand_visualization.py`
4. `feature_engineering.py`
5. `train_model.py`
6. `model_comparison.py`
7. `improve_features.py`
8. `train_improved_model.py`
9. `evaluation_report.py`

The cleaned source dataset must be placed in the `data` folder before running the scripts.

## Limitations and Future Improvements

- The dataset covers a limited historical period.
- The data combines City Hotel and Resort Hotel bookings.
- The model predicts booking-record counts, not actual room occupancy.
- The improved model's R² score is close to zero.
- A fair model comparison should use identical test dates.
- Future work could include separate hotel-type models, holiday and seasonal indicators, additional historical data, and further model tuning.

## Conclusion

This project demonstrates an end-to-end introductory machine learning workflow for hospitality demand analysis. It includes data preparation, feature engineering, visualization, model training, baseline comparison, and evaluation. The results also demonstrate why model evaluation and understanding limitations are important in predictive analytics.