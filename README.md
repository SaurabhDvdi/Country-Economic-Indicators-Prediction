# Economic Indicators Prediction using Machine Learning

## Overview

This project uses Machine Learning to predict key economic and social indicators for different countries based on historical data. The model is trained on country-level records and learns patterns from past observations to estimate future values of selected indicators.

The project predicts:

- Exports
- Fertility Rate
- GDP per Capita (GDPP)

using:

- Country
- Year (Edition)

The objective is to explore how machine learning can be applied to multi-output regression problems involving global economic and demographic data.

---

## Problem Statement

Economic and demographic indicators play a crucial role in understanding a country's development and growth. Analyzing historical trends and predicting future values can assist researchers, analysts, and policymakers in making informed decisions.

This project develops a machine learning model capable of predicting multiple indicators simultaneously from country and year information.

---

## Dataset

The dataset contains historical records for multiple countries across different years.

### Features

| Feature | Description |
|----------|-------------|
| Country | Name of the country |
| Edition | Year of observation |

### Target Variables

| Target | Description |
|---------|-------------|
| Exports | Export contribution indicator |
| Fertility | Fertility rate |
| GDPP | GDP per capita |

---

## Project Workflow

### 1. Data Collection
- Load dataset
- Inspect data structure
- Identify missing values

### 2. Data Preprocessing
- Handle categorical features
- Encode country names
- Prepare training and testing datasets

### 3. Exploratory Data Analysis
- Statistical summaries
- Distribution analysis
- Correlation analysis
- Data visualization

### 4. Model Training
- Multi-output regression approach
- Random Forest Regressor

### 5. Hyperparameter Tuning
- Grid Search Cross Validation
- Selection of optimal model parameters

### 6. Model Evaluation
- R² Score
- Mean Absolute Error (MAE)
- Performance comparison

### 7. Prediction
- Generate predictions for unseen country-year combinations

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- SciPy
- Joblib

---

## Machine Learning Model

### Algorithm

Random Forest Regressor

### Why Random Forest?

- Handles non-linear relationships effectively
- Reduces overfitting through ensemble learning
- Supports multi-output regression
- Robust performance on tabular datasets

---

## Evaluation Metrics

The model performance is evaluated using:

### R² Score

Measures how well the model explains variance in the target variables.

### Mean Absolute Error (MAE)

Measures the average prediction error.

### Cross Validation

Used to assess model stability and generalization capability.

---

## Project Structure

```text
Economic-Indicators-Prediction/
│
├── data/
│   └── dataset.csv
│
├── notebook/
│   └── Exports_Fertility_GDPP_Prediction.ipynb
│
├── models/
│   └── trained_model.pkl
│
├── screenshots/
│
├── requirements.txt
├── README.md
└── predict.py
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/economic-indicators-prediction.git
```

### Navigate to Project

```bash
cd economic-indicators-prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

Run the notebook:

```bash
jupyter notebook
```

Or execute prediction script:

```bash
python predict.py
```

Example Input:

```text
Country: India
Edition: 2025
```

Example Output:

```text
Predicted Exports: XXXX
Predicted Fertility: XXXX
Predicted GDPP: XXXX
```

---

## Results

The model successfully learns relationships between countries, years, and economic indicators, providing reasonable estimates for unseen observations.

Key achievements:

- Multi-output prediction
- Hyperparameter optimization
- Model evaluation using standard metrics
- Future year estimation capability

---

## Limitations

- Predictions beyond the training period are extrapolations.
- The model is trained on historical patterns and cannot account for unexpected economic events, policy changes, or global crises.
- Random Forest models are not specialized time-series forecasting models.

---

## Future Improvements

- Incorporate additional economic indicators
- Implement XGBoost and LightGBM models
- Add advanced feature engineering
- Compare performance with time-series forecasting techniques
- Deploy as a web application
- Build an interactive dashboard for predictions

---

## Learning Outcomes

This project demonstrates:

- Data preprocessing techniques
- Categorical feature encoding
- Multi-output regression
- Hyperparameter tuning
- Model evaluation
- Machine Learning workflow implementation
- Economic data analysis

---

## Author

Saurabh Dwivedi

BTech Computer Science & Data Science Graduate

Interested in:
- Machine Learning
- Data Analytics
- Backend Development
- Data Science Applications

---
