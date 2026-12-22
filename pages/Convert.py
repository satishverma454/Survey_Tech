import pandas as pd
import tempfile as tf
import streamlit as st
import tempfile 
import os
import matplotlib.pyplot as plt
import geopandas as gpd



st.title('File Format Converter',text_alignment='center')
st.text('In this section, you can do conversion of different file formats used in Geomatics Engineering. For example: converting shapefile into geojson, converting raw TS data to csv format, etc.')

file_upload=st.file_uploader(label="Upload your shapefile: .shp, .prj, .dbf, .shx",accept_multiple_files=True)
with st.container(key="buttons",width="content",horizontal_alignment="left") as cont:
    upload=st.button(label="Upload")

if upload and len(file_upload)>0 and any(file.name.lower().endswith(".shp") for file in file_upload):
    with tempfile.TemporaryDirectory() as tmpdir:
        for file in file_upload:
            file_path=os.path.join(tmpdir,file.name)
            with open(file_path,"wb") as f:
                f.write(file.getbuffer())
        st.success(f"Saved {len(file_upload)} files to {tmpdir}")
        st.write(f"Temporary directory {tmpdir} with contents: {os.listdir(tmpdir)}")

        # reading the file 
        shapefile=[f for f in os.listdir(tmpdir) if f.endswith(".shp")]
        sh_path=os.path.join(tmpdir,shapefile[0])
        name=os.path.basename(sh_path).split(".")[0]
        st.success(body=f"Reading the file {sh_path}")
        gdf=gpd.read_file(sh_path)
        st.dataframe(gdf)
        st.text(body=f"(row,col)={gdf.shape}\n memory={round(os.path.getsize(sh_path)/(1024**2),2)} MB")
        gdf_geojson=gdf.to_json()
        gdf.to_file(f"{name}.kml",driver="KML") # to_file()--> None and data in download_button, needs str, bytes of file like object i.e file
        gdf.to_file(f"{name}.gpkg",driver="GPKG")
        with open(f"{name}.kml","rb") as f:
            kml_file=f.read()# reads in bytes
        with open(f"{name}.gpkg","rb") as f:
            gpkg_file=f.read() # this file is written and it can be accessed outside with block; but not reading and writing
        gdf_prj=gdf.to_crs(crs=gdf.estimate_utm_crs().to_epsg())
        prj_json=gdf_prj.to_json()
        with st.container(border=False,key="exportbts",width="content",horizontal_alignment="distribute",vertical_alignment="center",horizontal=True):
            json_button=st.download_button("Export to geojson",data=gdf_geojson,file_name=f"{name}.geojson",on_click="ignore")
            kml_button=st.download_button("Export to kml",data=kml_file,on_click="ignore",file_name=f"{name}.kml")
            gpkg_button=st.download_button("Export to gpkg",data=gpkg_file,on_click="ignore",file_name=f"{name}.gpkg")
            prj_json=st.download_button(label="Export to projected geojson",data=prj_json,file_name=f"{name}_prj.geojson",on_click='ignore')
            
        fig,ax=plt.subplots()
        gdf.plot(ax=ax)
        
        st.pyplot(fig)
elif upload and len(file_upload)>0:
    st.error("Only shapefiles are allowed")

else:
    st.error('first upload file!')
    pass