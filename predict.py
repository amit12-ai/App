import numpy as np
import joblib
#model = joblib.load('saved/DTree_Diabetes.pkl')
def predict_diabetes(input):
    model = joblib.load('saved/DTree_Diabetes.pkl')
    result = model.predict(input)
    return result

