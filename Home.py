import streamlit as st
import pandas as pd


st.title("Welcome to Survey Camp Assistant")
st.markdown("""designed by <a href='https://github.com/satishverma454'>Satish Verma</a>""",unsafe_allow_html=True)

st.text("This is designed with the purpose of assisting the surveyors to manage the data they collect in the field. Imagine the whole day you collect data in the field and then you need to make a digital copy of the data so as to share to other environment, you would type each record manually and surveying is itself a tabular computation requiring absolute attention and time. Due to this, the task becomes overwhelming. So that to reduce the burden, I thought to design something that automates other tasks.\n\nAny feedback from the viewers is appreciated and will be considered for upadating the dashboard. Thank you!")



feed_back=st.text_area("Feedback here",max_chars=300,placeholder="Feedback of max characters 300")

def send_feedback():
    st.markdown("""<a href = 'mailto:satishsony1922@gmail.com'> </a>""")
send = st.button('Send',on_click = send_feedback)
if feed_back and send:

    st.success("Your feedback successfully sent.")

