import streamlit as st
from calculation_logic import update_df,rise_fall,distance_chainage,calculate_rl,calculate_next_chainage,arithmetic_check
import pandas as pd
import time

name = "levelling"
st.title('LEVELLING',text_alignment='center')
st.text("""This is the levelling section which is suitable for all type of levelling except cross section levelling. There is a dedicated section for cross section levelling. By default it uses rise/fall method. Users will be able to use height of instrument method too in future. Here you can record your levelling data in field. The features of this system includes the following:\n\n1. Auto rise, fall, RL calculation.\n2. Validates the observation before recording, so there is no chance of error\n3. Saves time by doing all calculation and validation.\n4. For fly levelling you can ignore IS column always and take the BS and FS reading at regular interva.""")

def show_guide():
    st.session_state['guide'] = True
def hide_guide():
    st.session_state['guide']=False
guide_btn=st.button('Guide',on_click=show_guide)
if 'guide' not in st.session_state:
    st.session_state['guide'] = True

if st.session_state['guide'] == True and guide_btn:
    st.header('Guide')
    with st.container(border=True):
        st.text("""1. You must input the distance, and other fields except remark. You will notice the compulsory field as the 'send' button will not show if something is missing.\n2. At the start, you are recommended to enter the known RL as it will be hidden in second input. If not, the RL will not be calculated or it will perform unexpectedly.\n3. If any row is wrong, just delete it instantly using 'delete last' button.\n4. Once you are done, you can download the excel file using download icon at the right corner of the table. All 'None' will be removed.\n5. It is recommended that you download the file once you are done before existing otherwise it will be lost as there is no service to store your project.""")
        st.button('Hide',on_click=hide_guide)

if name not in st.session_state:
    st.session_state[name]=pd.DataFrame(columns=['Distance','Chainage','BS','IS','FS','Rise','Fall','RL','Remarks'])

if 'df_show' not in st.session_state:
    st.session_state['df_show']=False

st.header('Profile levelling or differential levelling')
with st.container(border=True,key='backsight',horizontal=True,horizontal_alignment='center',vertical_alignment='center'):
    sight=st.selectbox('?',options=['BS','IS','FS'])
    distance=st.number_input('Distance',format='%.3f')
    top=st.number_input('Top',format='%.3f')
    middle=st.number_input('Middle',format='%.3f')
    bottom=st.number_input('Bottom',format='%.3f')
    remark=st.text_input('Remarks',placeholder='BM,Road corner,...')
    check=round((top+bottom)/2,3)
    if st.session_state[name].empty:
        
        rl=st.number_input('Known RL',format='%.3f')
        if all(reading!=0 for reading in [top,middle,bottom]) and check ==middle:
            st.success('Data valid')
            send=st.button('Send')
            if rl!=0 and check == middle and send:
                st.session_state[name].loc[0,'Distance']=distance
                st.session_state[name].loc[0,'Chainage']=distance_chainage(distance)
                st.session_state[name].loc[0,'RL']=rl
                st.session_state[name].loc[0,'BS']=middle
                st.session_state[name].loc[0,'Remarks']=remark
                st.session_state['df_show']=True

    elif all(reading!=0 for reading in [top,middle,bottom,distance]) and check==middle and st.session_state[name].empty==False:
        st.success('Data valid')
        send=st.button('Send')
        if send:
            if sight=='BS' and (st.session_state[name].loc[st.session_state[name].index[-1],['IS','FS']] != None).any() and len(st.session_state[name])>1:
                st.session_state[name].loc[st.session_state[name].index[-1],'BS']=middle
                st.session_state['df_show']=True
            elif sight == 'BS':
                data={
                    'BS':[middle],
                    'Distance':[distance],
                    'Remarks':[remark]
                }
                st.session_state['df_show']=True
                st.session_state[name]=update_df(st.session_state[name],data)
            elif sight=='IS':
                data={
                    
                        'IS':[middle],
                        'Distance':[distance],
                        'Remarks':[remark]
                    
                                        }
                                
                st.session_state['df_show']=True
                st.session_state[name]=update_df(st.session_state[name],data)
            else:
                data={
                       
                        'FS':[middle],
                        'Distance':[distance],
                        'Remarks':[remark]
                                                        }
                                                
                st.session_state['df_show']=True
                st.session_state[name]=update_df(st.session_state[name],data)

                
    else:
        st.error('Data not valid')
rise_fall(st.session_state[name])
calculate_rl(st.session_state[name])
calculate_next_chainage(st.session_state[name])

with st.container(border=False,height='content',width=900):
    if st.session_state['df_show']==True:
        st.dataframe(st.session_state[name])

if 'show_check' not in st.session_state:
    st.session_state['show_check'] = True

def show_check_func():
    st.session_state['show_check'] = True
arith_check=st.button('Arithmetic Check',on_click=show_check_func)

if arith_check and st.session_state['show_check'] == True:
    check_result=arithmetic_check(st.session_state[name])
    if check_result== 'Check not satisfied' or check_result==None:
        st.error(f"Arithmetic Check : {check_result}")
        time.sleep(3)
        st.session_state['show_check'] =False
    else:
        st.success(f"Arithmetic Check : {check_result}")
        time.sleep(3)
        st.session_state['show_check'] =False


def delete_last():
    if st.session_state[name].empty == False:
        st.session_state[name].drop(st.session_state[name].index[-1],inplace=True)

st.text(f"Data Entered = {len(st.session_state[name])}")
delete=st.button('Delete last',on_click=delete_last)


