# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 13:17:48 2026

@author: anush
"""

import pickle
import streamlit as st
from streamlit_option_menu import option_menu

#loading the saved models

diabetes_model=pickle.load(open('diabetes_model.sav','rb'))

heart_model=pickle.load(open('heart_disease_model.sav','rb'))

parkison_model=pickle.load(open('parkinsons_model.sav','rb'))

#sidebar for navigate

with st.sidebar:
    selected=option_menu('Multiple Disease Prediction System',
                         
                         ['Diabetes Prediction','Heart Disease Prediction','Parkinsons Prediction'],
                         
                         icons=['activity','heart','person'],
                         
                         default_index=0)
    
#prediction page

if(selected=='Diabetes Prediction'):
    
    #page title
    st.title('Diabetes Prediction using ML')
    
    #getting input data from user
    #column for input fields
    
    col1,col2,col3=st.columns(3)
    
    with col1:
        Pregnancies=st.text_input('Number of pregnancies')
    
    with col2:
        Glucose=st.text_input('Glucose level')
        
    with col3:
        BloodPressure=st.text_input('BloodPressure level')
        
    with col1:
        SkinThickness=st.text_input('SkinThickness level')
    
    with col2:
        Insulin=st.text_input('Insulin level')
        
    with col3:
        BMI=st.text_input('BMI level')
        
    with col1:
        DiabetesPedigreeFunction=st.text_input('DiabetesPedigreeFunction value')
        
    with col2:
        Age=st.text_input('Age')
    
    
    #code for prediction
    dia_diagnosis=''
    
    #creating button for prediction
    
    if(st.button('Diabetes Test Result')):
        dia_pred=diabetes_model.predict([[Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age]])
        
        if(dia_pred[0]==0):
            dia_diagnosis='The person is not diabetic'
        else:
            dia_diagnosis='The person is diabetic'
    
    st.success(dia_diagnosis)
    
if(selected=='Heart Disease Prediction'):
    
    #page title
    st.title('Heart Disease Prediction using ML')
    
    col1,col2,col3=st.columns(3)
    
    with col1:
        age=st.text_input('age')
    
    with col2:
        sex=st.text_input('sex')
        
    with col3:
        cp=st.text_input('cp value')
        
    with col1:
        trestbps=st.text_input('trestbps value')
        
    with col2:
        chol=st.text_input('chol value')
        
    with col3:
        fbs=st.text_input('fbs value')
        
    with col1:
        restecg=st.text_input('restecg value')
        
    with col2:
        thalach=st.text_input('thalach value')
        
    with col3:
        exang=st.text_input('exang value')
        
    with col1:
        oldpeak=st.text_input('oldpeak value')
        
    with col2:
        slope=st.text_input('slope value')
        
    with col3:
        ca=st.text_input('ca value')
        
    with col1:
        thal=st.text_input('thal value')
    
    
    #code for prediction
    heart_diagnosis=''
    
    #creating button for prediction
    
    if st.button('Heart Disease Test Result'):
        heart_pred=heart_model.predict([[float(age), float(sex), float(cp),
    float(trestbps), float(chol), float(fbs),
    float(restecg), float(thalach), float(exang),
    float(oldpeak), float(slope), float(ca), float(thal)]])
        
        if(heart_pred[0]==0):
            heart_diagnosis='The person does not have heart disease'
        else:
            heart_diagnosis='The person has heart disease'
    
    st.success(heart_diagnosis)
    
    
    
if(selected=='Parkinsons Prediction'):
    
    #page title
    st.title('Parkinsons Prediction using ML')
    
    col1,col2,col3,col4,col5=st.columns(5)
    
    with col1:
        MDVPFo=st.text_input('MDVP:Fo(Hz)')
        
    with col2:
        MDVPFhi=st.text_input('MDVP:Fhi(Hz)')
        
    with col3:
        MDVPFlo=st.text_input('MDVP:Flo(Hz)')
        
    with col4:
        MDVPJitter=st.text_input('MDVP:Jitter(%)')
        
    with col5:
        MDVPJitter=st.text_input('MDVP:Jitter(Abs)')
        
    with col1:
        MDVPRAP=st.text_input('MDVP:RAP')
        
    with col2:
        MDVPPPQ=st.text_input('MDVP:PPQ')
        
    with col3:
        JitterDDP=st.text_input('Jitter:DDP')
        
    with col4:
        MDVPShimmer=st.text_input('MDVP:Shimmer')
    
    with col5:
        MDVPShimmer=st.text_input('MDVP:Shimmer(dB)')
        
    with col1:
        ShimmerAPQ3=st.text_input('Shimmer:APQ3')
        
    with col2:
        ShimmerAPQ5=st.text_input('Shimmer:APQ5')
        
    with col3:
        MDVPAPQ=st.text_input('MDVP:APQ')
        
    with col4:
        ShimmerDDA=st.text_input('Shimmer:DDA')
        
    with col5:
        NHR=st.text_input('NHR')
        
    with col1:
        HNR=st.text_input('HNR')
        
    with col2:
        RPDE=st.text_input('RPDE')
        
    with col3:
        DFA=st.text_input('DFA')
        
    with col4:
        spread1=st.text_input('spread1')
        
    with col5:
        spread2=st.text_input('spread2')
        
    with col1:
        D2=st.text_input('D2')
        
    with col2:
        PPE=st.text_input('PPE')
    
    
    #code for prediction
    park_diagnosis=''
    
    #creating button for prediction
    
    if st.button('Parkinsons Test Result'):
        park_pred=parkison_model.predict([[MDVPFo,MDVPFhi,MDVPFlo,MDVPJitter,MDVPJitter,MDVPRAP,MDVPPPQ,JitterDDP,MDVPShimmer,MDVPShimmer,ShimmerAPQ3,ShimmerAPQ5,MDVPAPQ,ShimmerDDA,NHR,HNR,RPDE,DFA,spread1,spread2,D2,PPE]])
        
        if(park_pred[0]==0):
            park_diagnosis='The person does not have parkinsons disease'
        else:
            heart_diagnosis='The person has parkinsons disease'
    
    st.success(park_diagnosis)
    
    
   
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    