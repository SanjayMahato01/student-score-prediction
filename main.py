import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

df = pd.read_csv("./Exam_Score_Prediction.csv")

categorical_cols = df.select_dtypes(include=["object", "string", "category"]).columns

df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

X = df.drop("exam_score", axis=1)
y = df["exam_score"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

pred = model.predict(X_test)

print("r2", r2_score(y_test, pred))
print("MAE", mean_absolute_error(y_test, pred))

plt.scatter(y_test, pred)

plt.xlabel("Actual")
plt.ylabel("Predicted")

plt.show()
