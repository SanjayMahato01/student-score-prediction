# Student Exam Score Prediction

A simple Machine Learning regression project that predicts student exam scores using Scikit-learn.

## Features

- Load dataset using Pandas
- Encode categorical values using One-Hot Encoding
- Split dataset into training and testing data
- Train a Linear Regression model
- Evaluate model performance using:
  - R² Score
  - Mean Absolute Error (MAE)
- Visualize Actual vs Predicted values using Matplotlib

---

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Matplotlib
- UV (environment and dependency management)

---

## Project Structure

```txt
.
├── Exam_Score_Prediction.csv
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## Setup

### 1. Install UV

```bash
pip install uv
```

### 2. Clone the Repository

```bash
git clone <your-repository-url>
cd <project-folder>
```

### 3. Install Dependencies

```bash
uv sync
```

This will create the virtual environment and install dependencies automatically.

---

## Run Project

```bash
uv run python main.py
```

---

## Model Workflow

1. Load CSV dataset
2. Detect categorical columns
3. Convert categorical columns into numeric values using `pd.get_dummies()`
4. Split data into train/test sets
5. Train `LinearRegression`
6. Predict exam scores
7. Evaluate results
8. Plot Actual vs Predicted values

---

## Evaluation Metrics

### R² Score

Measures how well the model explains variance.

```text
Higher is better
Best = 1
```

### Mean Absolute Error (MAE)

Measures average prediction error.

```text
Lower is better
Best = 0
```

---

## Example Output

```text
r2 0.87
MAE 3.42
```

---

## Visualization

Scatter plot showing:

- X-axis → Actual Exam Scores
- Y-axis → Predicted Exam Scores

---


## Author
Sanjay Kumar Mahato
Created as a Machine Learning practice project.