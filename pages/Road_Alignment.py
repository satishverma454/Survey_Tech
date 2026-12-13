import streamlit as st
import pandas as pd
from calculation_logic import get_deflection,update_df,get_curve_elements,distance_chainage
import time 

name = "road_alignment"
st.title('Road Alignment Survey',text_alignment='center')
st.text("In this section, you can record the observation of road alignment survey that is used for setting out of the curves.")

if name not in st.session_state:
     st.session_state[name] = pd.DataFrame(columns=['IPs','Distance Between IPs','Deflection','Right/Left','Radius','Tangent Length','Curve Length','Mid-ordinate','Apex Distance','Ch. IP','Ch. BC','Ch. MC','Ch. EC','Bearing','Remarks'])


with st.container(border=True,vertical_alignment='center',gap='xxsmall',width='stretch'):

        with st.container(border=False,width='stretch',horizontal=True,vertical_alignment='center',horizontal_alignment='distribute',gap= 'xxsmall'):
            ip=st.text_input('IP', max_chars=5,width = 100)
            dist_ips=st.number_input('Distance Between IPs',format='%.3f',width=150)
            with st.expander(label='Deflection Angle',expanded=True,on_change='ignore',width=280):
                with st.container(border=False,horizontal=True,width=274,height='content',horizontal_alignment='distribute',vertical_alignment='center'):
                    deg=st.number_input('Degree',min_value=0,max_value=360,width=70)
                    minute=st.number_input('Minute',min_value=0,max_value=60,width=70)
                    second=st.number_input('Second',min_value=0.0,max_value=60.0,width=70,format='%.2f')
            right_left=st.selectbox('Right/Left',options=['R','L','No'],width=100)
        

        with st.container(border=False,horizontal=True,horizontal_alignment='distribute',vertical_alignment='center',width='stretch'):
            with st.expander(label='Known Bearing',expanded=True,width=280,on_change='ignore'):
                with st.container(border=False,horizontal=True,vertical_alignment='center',width =274,horizontal_alignment='distribute',gap='xxsmall'):
                    deg_bearing = st.number_input('Degree',min_value=0,max_value=360,key='deg',width=70)
                    minute_bearing = st.number_input('Minute',min_value=0,max_value=60,key='min',width=70)
                    second_bearing = st.number_input('Second',min_value=0.0,max_value=60.0,key='sec',width=70,format='%.2f')
            radius=st.number_input('Radius',min_value=0.0,format='%.3f',width=150)
            remarks = st.text_input('Remarks',max_chars=50,placeholder="Road corner, BM....")
            send = st.button('Send')


if send:
    data  = None

    if len(st.session_state[name])==1 and all(reading != 0 for reading in [deg_bearing,minute_bearing,deg,minute,dist_ips,radius]) and ip !=None:
        data = {
                "IPs":[ip],
                "Distance Between IPs":[dist_ips],
                "Deflection":[get_deflection(deg,minute,second)],
                "Right/Left":[right_left],
                "Radius" : [radius],
                "Bearing": [get_deflection(deg_bearing,minute_bearing,second_bearing)],
                "Remarks":[remarks]
            }
    elif len(st.session_state[name]) == 1 and any( reading == 0 for reading in [deg_bearing,minute_bearing]):
        st.error("Can't go ahead without first line's bearing")
        time.sleep(3)
        st.rerun()
    elif all(reading !=0 for reading in [dist_ips,deg,minute,second,radius]) and ip!=None:
        data = {
                "IPs":[ip],
                "Distance Between IPs":[dist_ips],
                "Deflection":[get_deflection(deg,minute,second)],
                "Right/Left":[right_left],
                "Radius":[radius],
                "Remarks":[remarks]
             }
    elif right_left == "No" and st.session_state[name].empty:
        data = {
              "IPs":[ip],
              "Distance Between IPs":[dist_ips],
              "Deflection":[get_deflection(deg,minute,second)],
              "Right/Left":[None],
              "Radius" : [None],
              "Ch. IP" : [distance_chainage(dist_ips)],
              "Ch. BC" : [None],
              "Ch. MC" : [None],
              "Ch. EC" : [None],
              "Bearing": [None]

         }
     
    elif all(reading !=0 for reading in [dist_ips,deg,minute,radius]) and ip!=None:
        data = {
            "IPs":[ip],
            "Distance Between IPs":[dist_ips],
            "Deflection":[get_deflection(deg,minute,second)],
            "Right/Left":[right_left],
            "Radius":[radius],
            "Remarks":[remarks]

        }
    elif st.session_state[name].empty ==False and all(reading != 0 for reading in [deg_bearing,minute_bearing]):
        st.error('Recording bearing in the middle not allowed.')
        time.sleep(3)
        st.rerun()
         
    else:
        st.error('Data Incomplete')
        time.sleep(3)
        st.rerun()
    if data != None:
        st.session_state[name]=update_df(st.session_state[name],data)
get_curve_elements(st.session_state[name])

st.dataframe(st.session_state[name])

def delete_last():
     if st.session_state[name].empty == False:
          st.session_state[name].drop(st.session_state[name].index[-1],inplace=True)  

st.text(f"Data Entered = {len(st.session_state[name])}")  
delete = st.button('Delete Last',on_click=delete_last)

