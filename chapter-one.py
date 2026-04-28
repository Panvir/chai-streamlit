import streamlit as st 
st.title("Hello chai app")
st.subheader("Brewed with streamlit")
st.text("Welcome to ypur first interactive app")
st.write("choose your fa variety of chaiuv")

chai=st.selectbox("Your fav chai : ",["Masala chai","Lemon chai","adarak chai","Kesar chai"])

st.write(f"Ypur choose {chai} exceleletn choice")

st.success("Ypur chai has been brewed")