import streamlit as st
st.title("Python DataScience")
st.write("Build a streamlit application")
st.header("Display anything")
st.image('download.jpeg')
st.button('Your Result')
st.radio('Gender',['male','female'])
st.selectbox('pick your option:',['water','Juice','Drinks'])
st.multiselect('choose a planet:',['jupiters','mars','moon'])
st.select_slider('pick a mark:',['Good','Bad','Excellent'])

#input widgets
st.number_input('Enter number:',0,100,1)
#Display progress and status with streamlit
st.balloons()
st.success('Congratulation Amit')
st.error('Bad luck')
st.warning('study properly Amit')