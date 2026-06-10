import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("dataset.csv")

X = data[['Area', 'Bedrooms']]
y = data['Price']

model = LinearRegression()
model.fit(X, y)

area = int(input("Enter Area: "))
bedrooms = int(input("Enter Bedrooms: "))

prediction = model.predict([[area, bedrooms]])

print("Predicted House Price:", int(prediction[0]))