import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score

data = pd.read_csv("../data/scoring.csv")
X = data.drop(columns=["default"]).values
Y = data["default"].values
print(data.head())

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2)
# print(X_train.shape, X_test.shape)
# print(Y_train.shape, Y_test.shape)

model = LogisticRegression(class_weight="balanced")
model.fit(X_train, Y_train)

# y_pred = model.predict(X_test)
# precision = precision_score(Y_test, y_pred)
# recall = recall_score(Y_test, y_pred)
#
# print(f"Отказано: {y_pred.mean() * 100:.0f}%")
# print(f"Точность: {precision * 100:.0f}%")
# print(f"Полнота: {recall * 100:.0f}%")

joblib.dump(model, "../data/model.pkl")