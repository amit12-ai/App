import streamlit as st
import numpy as np
from predict import predict_diabetes
st.title("Diabetes prediction app")
st.write("Input your data and check your diabetes:")
Glucose=st.number_input('Enter Glucose Level:',0,400,120)
Dfp =st.number_input('Enter DFP:',0,10,0)
age=st.number_input('Enter the age',20,80,50)

if st.button("predict"):
    input_data = [[Glucose,Dfp,age]]
    prediction = predict_diabetes(input_data)   #call function
    #print(prediction)
    #print(type(prediction))
    #print(prediction[0]) #index
    if prediction[0]==0:
        st.success('No diabetes,yahhoooo!')
        st.balloons()
    else:
        st.warning('Chance of Diabetes,see your doctor')