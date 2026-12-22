import streamlit as st
import pandas as pd
import time

if 'feedback' not in st.session_state:
    st.session_state['feedback'] = None

st.title('Survey Guru')
st.title("Welcome to Survey Guru - A Survey Assistant")
st.markdown("""designed by <a href='https://github.com/satishverma454'>Satish Verma</a>""",unsafe_allow_html=True)

st.text("This is designed with the purpose of assisting the surveyors to manage the data they collect in the field. Imagine the whole day you collect data in the field and then you need to make a digital copy of the data so as to share to other environment, you would type each record manually and surveying is itself a tabular computation requiring absolute attention and time. Due to this, the task becomes overwhelming. So that to reduce the burden, I thought to design something that automates other tasks.\n\nAny feedback from the viewers is appreciated and will be considered for upadating the dashboard. Thank you!")


st.session_state['feedback']=st.text_area("Feedback here",max_chars=300,placeholder="Feedback of max characters 300")

send = st.button('Send')
if st.session_state['feedback'] != None and send:

    st.success("Your feedback successfully sent.")
    time.sleep(2)
    st.session_state['feedback'] = None
    st.rerun()

