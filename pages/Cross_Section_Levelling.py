import streamlit as st
import pandas as pd
from calculation_logic import update_df,distance_chainage,calculate_RL_cross_section,calculate_next_chainage_cross_section
import numpy as np

name = "cross_section_levelling"
st.title('Cross Section Levelling',text_alignment='center')
st.text('In this section, you can do record the observations for cross section levelling.Refer to guide below for better use of this tool')

if 'cross_guide' not in st.session_state:
    st.session_state['cross_guide'] = False

def show_cross_guide():
    st.session_state['cross_guide'] = True
def hide_cross_guide():
    st.session_state['cross_guide'] = False

if st.button('Guide', on_click = show_cross_guide) and st.session_state['cross_guide'] == True:
    st.header('Guide')
    with st.container(border= True):
        st.text("""1. First reading is always BS. The system auto takes your reading as BS if you try to give other observation at first. Also, you must define the known RL always at the start.  \n2. You must define the right or left distance (not both) for the IS reading. If defined both, it records for left side. \n3. Use 'delete last' button to delete wrong inputs. \n4. Download your observations before you exit, otherwise it will be lost. 
""")
        st.text("Hope you understand! Have a good day!")
        st.button('Hide', on_click = hide_cross_guide)

if name not in st.session_state:
    st.session_state[name] = pd.DataFrame(columns=['Distance','Chainage','Distance Left','Distance Center','Distance Right','BS','IS','FS','HI','RL','Remarks'])

if 'send' not in st.session_state:
    st.session_state['send'] = False

if 'known_HI' not in st.session_state:
    st.session_state['known_HI'] = True
def send_btn():
    st.session_state['known_HI'] = False

with st.container(border=True,horizontal=True,horizontal_alignment='center',vertical_alignment='center',gap='xxsmall'):
    distance=st.number_input('Distance',format='%.3f')
    left_distance=st.number_input('Distance Left',format='%.3f')
    center_distance=st.number_input('Distance center',format='%.3f')
    right_distance=st.number_input('Distance Right',format='%.3f')
    sight=st.selectbox('Sight?',options=['BS','IS','FS'])
    top=st.number_input('Top',format='%.3f')
    middle=st.number_input('Middle',format='%.3f')
    bottom=st.number_input('Bottom',format='%.3f')
    check=round((top+bottom)/2,3)
    remarks=st.text_input('Remarks',max_chars=30,placeholder="BM,Road corner, Wall.....")

    if st.session_state[name].empty:
        rl = st.number_input('Known RL',format='%.3f')
        if all(reading != 0 for reading in [top,middle,bottom]) and check == middle:
            st.success("Data Valid")
            send = st.button('Send')
            if rl != 0 and send:
                st.session_state[name].loc[0,'Distance'] = distance
                st.session_state[name].loc[0,'Chainage'] = distance_chainage(distance)
                st.session_state[name].loc[0,'BS'] = middle
                st.session_state[name].loc[0,'RL'] = rl
                st.session_state[name].loc[0,'Remarks'] = remarks
    
    elif st.session_state[name].empty == False and all(reading != 0 for reading in [top,middle,bottom]) and check == middle:
        st.success("Data Valid")
        send = st.button('Send')

        if send:
            data = None

            if sight=='BS' and pd.notna((st.session_state[name].loc[st.session_state[name].index[-1],'FS'])) and len(st.session_state[name])>1:
                st.session_state[name].loc[st.session_state[name].index[-1],'BS']=middle

            elif sight not in ['BS', 'FS']:
                if left_distance != 0:
                    data = {
                        'Distance Left':[left_distance],
                        'IS':[middle],
                        'Remarks':[remarks]
                    }
                elif distance != 0:
                    data = {
                        'Distance':[distance],
                        'IS':[middle],
                        'Remarks':[remarks]
                    }
                else:
                    data = {
                        'Distance Right':[right_distance],
                        'IS':[middle],
                        'Remarks':[remarks]
                    }
            elif sight == 'BS':
                data = {
                    'Distance':[distance],
                    'BS':[middle],
                    'Remarks':[remarks]
                }
            elif sight == 'FS' and left_distance != 0 :
                
                data = {
                    'Distance':[distance],
                    'Distance Left':[left_distance],
                    'FS':[middle],
                    'Remarks':[remarks]
                }
            elif sight == 'FS' and right_distance != 0 :
                data = {
                    'Distance':[distance],
                    'Distance Right':[right_distance],
                    'FS':[middle],
                    'Remarks':[remarks]
                }
            elif sight == 'FS' and center_distance != 0:
                data = {
                    'Distance':[distance],
                    'Distance Center':[center_distance],
                    'FS':[middle],
                    'Remarks':[remarks]
                }

            else:
                pass
            st.session_state[name] = update_df(st.session_state[name],data)
    else:
        st.error('Invalid Data')


calculate_next_chainage_cross_section(st.session_state[name])
calculate_RL_cross_section(st.session_state[name])
st.dataframe(st.session_state[name])
def delete_last_row():
    if st.session_state[name].empty == False:
        st.session_state[name].drop(st.session_state[name].index[-1],inplace=True)

st.text(f"Data Entered = {len(st.session_state[name])}")
delete_last=st.button('Delete Last',on_click=delete_last_row)
