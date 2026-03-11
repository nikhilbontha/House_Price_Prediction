# step-1 : load raw data
# step-2 : Identifying x and y (input or output)
# step-3 : split data into train and test

import pandas as pd
from sklearn.model_selection import train_test_split


def load_and_split_data():

    data = pd.read_csv("../data/raw/house_price_dataset.csv")

    x = data[['Area_sqft','Bedrooms','Bathrooms','Stories',
              'Parking_Available','House_Age_Years','Location_Rating']]

    y = data['Price_Lakhs']

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2
    )

    return x_train, x_test, y_train, y_test