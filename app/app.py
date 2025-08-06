import pickle
import streamlit as st
import numpy as np
from sklearn.ensemble import RandomForestRegressor  # Add this import
from sklearn.linear_model import RidgeClassifier   # Add this import
from PIL import Image

# loading the model

# Open the file in binary read mode
with open('D:/R&D/ML-pip/app/random_forest_regressor.sav', 'rb') as file:
    loaded_model_reg = pickle.load(file)
loaded_model_classifier = pickle.load(open('D:/R&D/ML-pip/app/ridge_classifier.sav','rb'))

#creating a function for prediction
def abalone_age_prediction(input_data_reg,input_data_classifier):

  # for random forest regression
  input_data_as_numpy_array1 = np.array(input_data_reg)
  input_data_reshaped1=input_data_as_numpy_array1.reshape(1,-1)
  prediction_value = loaded_model_reg.predict(input_data_reshaped1)
  val = round(prediction_value[0],1)
   
  # for logistic ridge regression classifier 
  input_data_as_numpy_array2 = np.array(input_data_classifier)
  input_data_reshaped2=input_data_as_numpy_array2.reshape(1,-1)   
  prediction_category = loaded_model_classifier.predict(input_data_reshaped2)


  if (prediction_category[0] == 0):
    output = f'It\'s a Young abalone of age {val}'
  elif (prediction_category[0] == 1):
    output = f'It\'s an Adult abalone of age {val}'
  else :
    output = f'It\'s an Old abalone of age {val}'

  return output

#creating the steamlit interface
def main():
  
  # title
  #st.title("Abalone Age Prediction Web App")
  st.markdown(
    "<h1 style='color: #09C9C7; font-family: Serif, sans-serif;'>Abalone Age Prediction Web App</h1>",
    unsafe_allow_html=True)
  
  # add image
  image=Image.open("./image/abalone2.jpg")
  st.image(image)

  # getting the input data from user
  st.write("#### Length (dm) ")
  length = st.text_input("Longest shell measurment of the Abalone ")
  st.write("#### Diameter (dm)")
  diameter = st.text_input("Diameter : Measurement perpendicular to length of the Abalone ")
  st.write("#### Height (dm)")
  height = st.text_input("Height of the Abalone with meat in shell")
  st.write("#### Whole Weight (g)")
  whole_weight = st.text_input("The whole weight of the Abalone")
  st.write("#### Shucked Weight (hg)")
  shucked_weight = st.text_input("Weight of the meat in abalone the Abalone ")
  st.write("#### Viscera Weight (hg) ")
  viscera_weight = st.text_input(" The gut weight of the Abalone after bleeding ")
  st.write("#### Shell Weight (hg) ")
  shell_weight = st.text_input(" Weight of the shell of the Abalone after being dried ")
  st.write("#### Gender ")
  Sex = st.selectbox("Select the gender of Abalone",('Infant','Male','Female'))

  # converting input values to numeric (float)
  length = float(length) if length else 0.0
  diameter = float(diameter) if diameter else 0.0
  height = float(height) if height else 0.0
  whole_weight = float(whole_weight) if whole_weight else 0.0
  shucked_weight = float(shucked_weight) if shucked_weight else 0.0
  viscera_weight = float(viscera_weight) if viscera_weight else 0.0
  shell_weight = float(shell_weight) if shell_weight else 0.0

  # assigning the value when given the name
  if (Sex=='Infant'):
    Sex_Infant = 1
    Sex_Male = 0
  elif (Sex=='Male'):
    Sex_Infant = 0
    Sex_Male = 1
  else:
    Sex_Infant = 0
    Sex_Male = 0

  # need to provide standardized inputs since we used to standardize the values when model training
  Length=(length-0.524038)/0.120061
  Diameter=(diameter-0.407915)/0.099210
  Height = (height-0.139256)/0.038378
  Whole_weight=(whole_weight-0.828730)/0.489987
  Shucked_weight=(shucked_weight-0.359304)/0.221705
  Viscera_weight=(viscera_weight-0.180595)/0.109525
  Shell_weight=(shell_weight-0.238794	)/0.139172

  # lists required for two models
  list1=[length, diameter, height, whole_weight, shucked_weight,viscera_weight, shell_weight, Sex_Infant, Sex_Male] # for regression
  #convert the above list to numeric
  numeric_list1 = [float(value) if isinstance(value, (str, int)) else value for value in list1]

  list2=[Length, Diameter, Height, Whole_weight, Shucked_weight,Viscera_weight, Shell_weight, Sex_Infant, Sex_Male] # for classifier

  #code for prediction
  age_prediction = ''

  # create a button for prediction
  if st.button('Calculate Abalone Age'):
    age_prediction = abalone_age_prediction(numeric_list1,list2)
    
    
  st.success(age_prediction)



if __name__ == '__main__':
   main()