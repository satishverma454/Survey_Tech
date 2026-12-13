import pandas as pd
import streamlit as st
import numpy as np
import math 

if 'last_hi' not  in st.session_state:
    st.session_state['last_hi'] =None


def update_df(df,data):
    new_df=pd.DataFrame(data)
    df=pd.concat([df,new_df],ignore_index=True)
    return df


def rise_fall(df):
    for i in range(len(df)):
        diff = None
        if i+1<=len(df)-1:
            if df.loc[i,'BS'] != None and df.loc[i+1,'FS'] != None and (df.loc[i,['IS','FS']].isna() ).all() and (df.loc[i+1,['BS','IS']].isna()).all():
                diff = df.loc[i,'BS'] - df.loc[i+1,'FS']

            elif df.loc[i,'BS'] != None and df.loc[i+1,'IS'] != None and (df.loc[i,['IS','FS']].isna()).all() and (df.loc[i+1,['BS','FS']].isna()).all():
                diff = df.loc[i,'BS'] - df.loc[i+1,'IS']

            elif df.loc[i,'IS'] != None and df.loc[i+1,'IS'] != None and (df.loc[i,['BS','FS']].isna()).all() and (df.loc[i+1,['BS','FS']].isna()).all():
                diff = df.loc[i,'IS'] - df.loc[i+1,'IS']

            elif df.loc[i,'IS'] != None and df.loc[i+1,'FS'] != None and (df.loc[i,['BS','FS']].isna()).all() and (df.loc[i+1,['BS','IS']].isna()).all():
                diff = df.loc[i,'IS'] - df.loc[i+1,'FS']

            elif df.loc[i,'BS'] != None and df.loc[i,'FS'] != None and df.loc[i+1,'IS'] != None and (df.loc[i+1,['BS','FS']].isna()).all():
                diff = df.loc[i,'BS'] - df.loc[i+1,'IS']

            elif df.loc[i,'BS'] != None and df.loc[i,'FS'] != None and df.loc[i+1,'FS'] != None and (df.loc[i+1,['BS','IS']].isna()).all():
                diff = df.loc[i,'BS'] - df.loc[i+1,'FS']

            elif df.loc[i+1,'BS'] != None and df.loc[i+1,'FS'] != None and df.loc[i,'IS'] != None and (df.loc[i,['BS','FS']].isna()).all():
                diff = df.loc[i,'IS'] - df.loc[i+1,'FS']

            else:
                diff = None
                
        print(f'Row = {i+1} and diff = {diff}')
        if diff != None:
            if i+1 <= len(df)-1:
                if diff < 0:
                    df.loc[i+1,'Fall'] = abs(round(diff,3))
                if diff >= 0:
                    df.loc[i+1,'Rise'] = round(diff,3)
    return None


def calculate_rl(df):
    for i in range(len(df)):
        if i+1 <= len(df)-1:
            if pd.notna(df.loc[i+1,'Fall']):
                print('FAll checked')
                df.loc[i+1,'RL'] = round(df.loc[i,'RL'] - df.loc[i+1,'Fall'],3)

            else:
                print('Rise checked')
                df.loc[i+1,'RL'] = round(df.loc[i,'RL'] + df.loc[i+1,'Rise'],3)
    return None


def distance_chainage(distance):
    if distance >=0 and distance <10:
        chain=f'0 + 00{distance:.3f}'
    elif distance>=10 and distance < 100:
        chain = f'0 + 0{distance:.3f}'
    elif distance >=100 and distance < 1000:
        chain = f'0 + {distance:.3f}'
    elif distance >=1000:
        first_term = distance/1000
        chain = f'{round(first_term,0)} + { distance_chainage(distance-1000)}'
    else:
        chain = f'0 + 000'
    return chain 

def get_chainage_dec(value):
    dist_km = float(value.split("+")[0])
    dist_m = float(value.split("+")[1])
    return round(dist_km + dist_m,3)

def calculate_next_chainage(df):
    if len(df)>0:
        for i in range(1,len(df)):
            sum = 0 
            for j in range(i+1):
                sum += df.loc[j,'Distance'] 
            df.loc[i,'Chainage'] = distance_chainage(sum)

    



def arithmetic_check(df):
    if df.empty == False:
        
        
        first_rl=df.loc[0,'RL']
        if pd.notna(df.loc[df.index[-1],'FS']):
            last_rl=df.loc[df.index[-1],'RL']
        elif pd.notna(df.loc[df.index[-1],'IS']) != 0:
            last_rl = df.loc[df.index[-2],'RL']

        df=df.fillna(0)
        BS_sum=df['BS'].sum()
        FS_sum=df['FS'].sum()
        Rise_sum = df['Rise'].sum()
        Fall_sum = df['Fall'].sum()


        diff1 = BS_sum - FS_sum
        diff2 = Rise_sum - Fall_sum
        diff3 = last_rl - first_rl
        if diff1 == diff2 == diff3:
            return f"BS_sum - FS_sum = Rise_sum - Fall_sum = Last_RL - First_RL = {diff1}"
        else:
            return f"Check not satisfied"



def calculate_RL_cross_section(df):
    if df.empty == False and len(df) == 1:
        df.loc[0,'HI'] = df.loc[0,'BS'] + df.loc[0,'RL']
        st.session_state['last_hi'] = df.loc[0,'HI']
    elif df.empty == False:
        for i in range(1,len(df)):
            if pd.isna(df.loc[i,'IS']) != True:
                df.loc[i,'RL'] = st.session_state['last_hi'] - df.loc[i,'IS']
            elif (df.loc[i,['BS','FS']].isna() == False).all():
                df.loc[i,'HI'] = df.loc[i,'BS'] + df.loc[i, 'RL']
                st.session_state['last_hi'] = df.loc[i,'HI']

            elif pd.isna(df.loc[i,'FS']) == False:
                df.loc[i,'RL'] = st.session_state['last_hi'] - df.loc[i,'FS']
            else:
                pass

def calculate_next_chainage_cross_section(df):
    if df.empty ==False:
        for i in range(1,len(df)):
            sum = 0
            for j in range(i+1):
                if pd.isna(df.loc[j,'IS']) == True:
                    sum += df.loc[j,'Distance']
                elif pd.isna(df.loc[j,'IS']) != True and pd.isna(df.loc[j,'Distance'])==False:
                    sum += df.loc[j,'Distance']
                else:
                    pass
            if pd.isna(df.loc[i,'IS']) == True:
                df.loc[i,'Chainage'] = distance_chainage(sum)
            elif pd.isna(df.loc[i,'IS']) == False and pd.isna(df.loc[i,'Distance']) == False:
                df.loc[i,'Chainage'] = distance_chainage(sum)
            else:
                pass

def get_deflection(deg,minute,second)->str:
    return f"{deg}° {minute}' {second}\""

def decimal_to_dms(value):
    deg = int(value)
    minute = int((value - deg ) * 60)
    second = round((((value - deg) * 60) - minute ) * 60,3)

    return f"{deg}° {minute}' {second}\""

    
def get_deflection_dec(value):
    if value == None:
        return 0
    else:
        deg = float(value.split("°")[0])
        min_ = float(value.split("°")[1].split("'")[0])
        sec = float(value.split("°")[1].split("'")[1].strip('"'))
        return round(deg + min_ / 60 + sec / 3600,3)




def calculate_nex_chainage_road(df):
    if df.empty==False:
        for i in range(1,len(df)):
            sum = get_chainage_dec(df.loc[0,"Ch. IP"]) 
            for j in range(i+1):
                sum += df.loc[j,"Distance Between IPs"]
            df.loc[i,"Ch. IP"] = distance_chainage(sum)

def get_curve_elements(df):
    df["Tangent Length"] = round(df["Radius"] * np.tan(np.radians(df["Deflection"].apply(get_deflection_dec))/2),3)
    df["Curve Length"] = round(math.pi * df["Radius"] * df["Deflection"].apply(get_deflection_dec)/180,3)
    df["Mid-ordinate"] = round(df["Radius"] * (1 - np.cos(np.radians(df["Deflection"].apply(get_deflection_dec))/2)),3)
    df["Apex Distance"] = round(df["Radius"] * (1/np.cos(np.radians(df["Deflection"].apply(get_deflection_dec)/2)) - 1),3)
    df.fillna(0)
    calculate_nex_chainage_road(df)
    df["Ch. BC"] = (df["Ch. IP"].apply(get_chainage_dec) - df["Tangent Length"]).apply(distance_chainage)
    df["Ch. MC"] = (df["Ch. BC"].apply(get_chainage_dec) + df["Curve Length"]/2).apply(distance_chainage)
    df["Ch. EC"] = (df["Ch. BC"].apply(get_chainage_dec) + df["Curve Length"]).apply(distance_chainage)

    print("Above this")

    for i in range(2,len(df)):
        print('getting here .....................')


        if df.loc[i-1,'Right/Left'] == 'L':
            diff = get_deflection_dec(df.loc[i-1,'Bearing']) - get_deflection_dec(df.loc[i-1,'Deflection'])

            print(df.loc[i-1,'Bearing'])
            print(df.loc[i-1,'Deflection'])
            if diff <0:
                diff = diff + 360
            print(diff)

        elif df.loc[i-1,'Right/Left'] == 'R':
            diff = get_deflection_dec(df.loc[i-1,'Bearing']) + get_deflection_dec(df.loc[i-1,'Deflection'])
            print(diff)
            print(df.loc[i-1,'Bearing'])
            print(df.loc[i-1,'Deflection'])
            if diff >360:
                diff = diff - 360
      
        df.loc[i,"Bearing"] = decimal_to_dms(diff)
        

