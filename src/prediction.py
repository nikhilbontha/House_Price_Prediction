import numpy as np
import pickle

class HousePricePredictor:

    def __init__(self):

        with open('artifacts/scaler.pkl', 'rb') as f:
            self.scaler = pickle.load(f)

        with open('artifacts/model.pkl', 'rb') as f:
            self.model = pickle.load(f)

    def prediction(self, Area_sqft, Bedrooms, Bathrooms, Stories,
                   Parking_Available, House_Age_Years, Location_Rating):

        input = np.array([[Area_sqft, Bedrooms, Bathrooms, Stories,
                           Parking_Available, House_Age_Years, Location_Rating]])

        scaled_input = self.scaler.transform(input)

        result = self.model.predict(scaled_input)

        return result[0]