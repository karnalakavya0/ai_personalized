import streamlit as st
import pandas as pd
import numpy as np
import model
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Learning Platform",layout="wide")

st.title("AI Based Personalized Learning Platform")

menu=["Home","Register","Login","Course Recommendation","Quiz","Dashboard"]

choice=st.sidebar.selectbox("Navigation",menu)

# HOME PAGE
if choice=="Home":

    st.header("Welcome to AI Learning Platform")

    st.write("""
    This platform uses Artificial Intelligence and Machine Learning
    to analyze student performance and recommend personalized courses.
    """)

# REGISTER
elif choice=="Register":

    st.subheader("Create Account")

    username=st.text_input("Username")
    password=st.text_input("Password",type="password")

    if st.button("Register"):

        df=pd.DataFrame([[username,password]],
        columns=["username","password"])

        df.to_csv("users.csv",mode="a",header=False,index=False)

        st.success("Account Created Successfully")

# LOGIN
elif choice=="Login":

    st.subheader("Login")

    username=st.text_input("Username")
    password=st.text_input("Password",type="password")

    if st.button("Login"):

        data=pd.read_csv("users.csv",names=["username","password"])

        if ((data["username"]==username)&
            (data["password"]==password)).any():

            st.success("Login Successful")

        else:

            st.error("Invalid Credentials")

# RECOMMENDATION
elif choice=="Course Recommendation":

    st.subheader("AI Course Recommendation")

    course=st.selectbox(
        "Select Course",
        ["Python","Machine Learning","Data Science","Web Development"]
    )

    score=st.slider("Enter Previous Test Score",0,100)

    if st.button("Generate Recommendation"):

        level=model.recommend(score)

        st.success(f"Recommended Level: {level}")

        st.write(f"For {course}, start with {level} level content.")

# QUIZ
elif choice=="Quiz":

    st.subheader("Simple Quiz")

    q1=st.radio(
        "Python is?",
        ["Programming Language","Database","Operating System"]
    )

    score=0

    if q1=="Programming Language":
        score+=1

    if st.button("Submit Quiz"):
        st.success(f"Your Score: {score}")

# DASHBOARD
elif choice=="Dashboard":

    st.subheader("Learning Analytics")

    progress=np.random.randint(40,100,5)

    df=pd.DataFrame({
        "Course":["Python","ML","DS","Web","AI"],
        "Score":progress
    })

    st.bar_chart(df.set_index("Course"))