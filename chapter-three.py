import streamlit as st

st.title("Chai Taste Poll")

col1,col2=st.columns(2)

with col1:
    st.header("Maslaa chai ha")
    st.image("https://images.pexels.com/photos/35566141/pexels-photo-35566141.jpeg",width=200)
    vote1=st.button("Vote Masala chai")

with col2:
    st.header("Adrk chai")
    st.image("https://images.pexels.com/photos/15142001/pexels-photo-15142001.jpeg",width=200)
    vote2=st.button("Vote Adrak chai")

if vote1:
    st.success(" Thanks for voting Msala chai")
elif vote2:
    st.success("Thanks for voting Adrak chai")

name=st.sidebar.text_input("Enter ypur name")
tea=st.sidebar.selectbox("Choose your chai",["masala","kesar","adrak"])

st.write(f"Welcome {name} and your {tea} is getting ready")

with st.expander("Show chai making Instructiion"):
    st.write("""
    1. Boil water with the tea leaves
    2. jello ji
             
 """)
    
st.markdown("### chai wlcome")
st.markdown("> Bloquecode")