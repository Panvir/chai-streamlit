import streamlit as st
st.title("Chai Maker APP")

if st.button("Make chai"):
    st.success("Chai brewed")

add_masala=st.checkbox("Add mAsala")
if add_masala:
    st.write("Masla added to cypur chai")

tea_type=st.radio("Pick Ypur chai base: ", ["Mild","Water","juice"])

st.write(f" selected value is : {tea_type}")

flavour=st.selectbox("Choose flavour",["adrai","kesar","Tulsi"])
st.write(f"Selected base : {flavour}")


sugar=st.slider("Sugar level",0,5,4)
st.write(f"Selected suagr leevel : {sugar}")

cups=st.number_input("How many niumber", min_value=1,max_value=10,step=1)
st.write(f"Selected suagr leevel : {cups}")

name=st.text_input("Enter your name")
if name:
    st.write(f"Your name is {name} !")

dob=st.date_input("Select your of birth")
st.write(f"your dob is  : {dob}")