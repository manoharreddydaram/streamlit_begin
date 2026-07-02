import streamlit as st

st.title("Student Grade Calculator")

name = st.text_input("Student Name")

m1 = st.number_input("Math Marks",0,100)
m2 = st.number_input("Science Marks",0,100)
m3 = st.number_input("English Marks",0,100)

if st.button("Calculate"):

    total = m1+m2+m3

    avg = total/3

    st.success(f"Hello {name}")

    st.write("Total =", total)

    st.write("Average =", avg)