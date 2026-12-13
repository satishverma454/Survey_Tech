import streamlit as st
import Space_dtype as sdt

st.title('Coordinate Converter',text_alignment='center')
st.text("Here, you can convert the coordinates from WGS 84 to UTM back and forth. This is included here because in the field sometimes, we may need the projected coordinates of points for example: in topographic survey, while establishing control points, if it is in WGS 84, you can easily use this tool to convert to UTM. Likewise, if WGS 84 coordinate is of interest and you have UTM coordinate, you can use this to convert back. ")





with st.container(border=True,key="conv",width="content",height="content",horizontal=True,horizontal_alignment="center",vertical_alignment="center",gap="medium",autoscroll=True):
        st.title("Geographic to UTM Converter")
        latitude=st.number_input(label="Latitude",format="%.8f",step=1.0,min_value=-90.000,max_value=90.000,key="lat")
        longitude=st.number_input(label="Longitude",format="%.8f",step=1.0,min_value=-180.0,max_value=180.0,key="lon")
        convert=st.button(label="Convert",key="conv_trig")
        if convert:
            point=sdt.PointObject(lat=latitude,lon=longitude)
            point.to_utm_projection()
            with st.container(width="content",horizontal=True,horizontal_alignment="distribute"):
                with st.container(border=True,key="northing",width="content"):

                    st.text(f"Northing: {point.northing:,.4f} m")
                with st.container(border=True,key="easting",width="content"):
                    st.text(f"Easting: {point.easting:,.4f} m")
                with st.container(border=True,key="zone",width="content"):
                    if latitude>0:
                        st.text(f"Zone: {point.zone} N")
                    else:
                        st.text(f"Zone: {point.zone} S")