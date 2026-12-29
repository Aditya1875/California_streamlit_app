import streamlit as st
import numpy as np
import joblib
#--------------------------------------------------
obj=joblib.load('california.joblib')
model=obj['model']
cols=obj['columns']
#--------------------------------------------------

st.title("California Housing Price Prediction")
In=[]
for i in cols:
    v= st.number_input(f"Enter {i} values:")
    In.append(v)
if st.button("Click"):
    out=model.predict([In])
    st.success(f"The Median House Value is: {out}")