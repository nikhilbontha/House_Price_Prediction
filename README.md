# House_Price_Prediction
# House Price Prediction using Machine Learning

## Project Overview

The **House Price Prediction System** is a Machine Learning application that predicts the estimated price of a house based on important property features such as area, number of bedrooms, bathrooms, house age, parking availability, and location rating.

This project uses **Multiple Linear Regression** to model the relationship between house characteristics and their prices. The system allows users to input house details through a **Streamlit web interface** and instantly receive a predicted house price.

---

## Problem Statement

Estimating the correct price of a house is a challenging task in the real estate market because property prices depend on multiple factors such as house size, number of rooms, location quality, and other amenities.

Manual estimation can lead to inaccurate pricing and poor decision-making. Therefore, this project aims to develop a **machine learning model that predicts house prices automatically using historical housing data**.

---

## Objective

* Build a machine learning model to predict house prices.
* Use **Exploratory Data Analysis (EDA)** to understand the dataset.
* Apply **Multiple Linear Regression** to learn relationships between features and house prices.
* Deploy the model using **Streamlit** for user interaction.

---

## Dataset Description

The dataset contains information about different houses and their features.

| Feature           | Description                            |
| ----------------- | -------------------------------------- |
| Area_sqft         | Area of the house in square feet       |
| Bedrooms          | Number of bedrooms                     |
| Bathrooms         | Number of bathrooms                    |
| Stories           | Number of floors in the house          |
| Parking_Available | Number of parking spaces               |
| House_Age_Years   | Age of the house                       |
| Location_Rating   | Quality rating of the location (1–5)   |
| Price_Lakhs       | Target variable – house price in lakhs |

---

## Why Multiple Linear Regression?

Multiple Linear Regression is used because:

* The **target variable (house price)** is continuous.
* The price depends on **multiple independent variables** such as area, bedrooms, and bathrooms.
* Exploratory Data Analysis shows a **linear relationship between house features and price**.

The regression model predicts the house price using the following formula:

Price = β0 + β1(Area) + β2(Bedrooms) + β3(Bathrooms) + β4(Stories) + β5(Parking) + β6(Age) + β7(Location)

---

## Project Structure

```
House_Price_Prediction
│
├── artifacts
│   ├── model.pkl
│   └── scaler.pkl
│
├── data
│   ├── raw
│   │   └── house_price_dataset.csv
│   └── processed
│
├── src
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── model_training.py
│   └── prediction.py
│
├── app.py
├── requirements.txt
└── README.md
```

---

## Machine Learning Pipeline

### 1 Data Preprocessing

* Load raw dataset
* Select input features and target variable
* Split data into training and testing sets

### 2 Feature Engineering

* Apply **StandardScaler** to normalize the data
* Save processed data
* Save scaler object

### 3 Model Training

* Train **Linear Regression model**
* Fit the model on training data
* Save the trained model as `model.pkl`

### 4 Prediction

* Load trained model and scaler
* Accept user input features
* Predict house price

### 5 Deployment

* Build a **Streamlit web application**
* Users enter house features
* Model predicts the estimated price instantly

---

## Installation

Clone the repository

```
git clone https://github.com/yourusername/house-price-prediction.git
```

Navigate to the project folder

```
cd house-price-prediction
```

Install required libraries

```
pip install -r requirements.txt
```

---

## Run the Project

Train the model

```
python src/feature_engineering.py
python src/model_training.py
```

Run the Streamlit application

```
streamlit run app.py
```

---

## Output

The application will display a **predicted house price in lakhs** based on the input features provided by the user.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Machine Learning
* Linear Regression

---

## Future Improvements

* Use larger real estate datasets
* Implement advanced models such as Random Forest or XGBoost
* Add graphical data analysis (EDA)
* Deploy the application on cloud platforms

---

## Author

**Nikhil Bontha**
BTech – Artificial Intelligence & Machine Learning
Anurag University
