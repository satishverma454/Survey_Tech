import geopandas as gpd
import matplotlib.pyplot as plt
from math import radians, sin, cos, atan2,sqrt,tan
import math
import streamlit as st

class SpaceGeometry:
    def __init__(self,crs="EPSG:4326"):
        self.crs=crs

    

    def to_crs(self,new_crs):
        self.crs=new_crs
        return self.crs

    def to_utm_projection(self): # instance method
        lat_dg=self.lat
        lon_dg=self.lon
        a=6378137
        f=1/298.257223563 # flattening
        e2=2*f-f**2 # first eccentricity squared
        e_2=e2/(1-e2) # second eccentricity squared

        
        zone=math.floor((lon_dg+180)/6)+1
        cm=(zone-1)*6-180+3 # central meridian
        dlon=radians(lon_dg-cm) # distance of given point from central meridan along longitude

        A=cos(radians(lat_dg))*dlon
        N=a/sqrt(1-e2*sin(radians(lat_dg))**2) # radius of curvature in prime vertical   
        T=tan(radians(lat_dg))**2
        C=e_2*cos(radians(lat_dg))**2

        M=a*((1-e2/4-3*e2**2/64-5*e2**3/256)*radians(lat_dg)-(3*e2/8+3*e2**2/32+45*e2**3/1024)*sin(2*radians(lat_dg))+(15*e2**2/256+45*e2**3/1024)*sin(4*radians(lat_dg))-(35*e2**3/3072)*sin(6*radians(lat_dg)))
            # meridional arc

        easting=round(500000+0.9996*N*(A+(1-T+C)*A**3/6+(5-18*T+T**2+72*C-58*e_2)*A**5/120),4)

        hemisphere=None
        if lat_dg>0:
            hemisphere="N"
            northing=round(0.9996*(M+N*tan(radians(lat_dg))*(A**2/2+(5-T+9*C+4*C**2)*A**4/24)+(61-58*T+T**2+600*C)*A**6/720),4)
        else:
            hemisphere="S"
            northing=round(10000000+0.9996*(M+N*tan(radians(lat_dg))*(A**2/2+(5-T+9*C+4*C**2)*A**4/24)+(61-58*T+T**2+600*C)*A**6/720),4)


        self.easting=easting
        self.northing=northing
        self.hemisphere=hemisphere
        self.zone=zone
        return self

    
    def distance(point1,point2):
        x1=point1.easting
        x2=point2.easting
        y1=point1.northing
        y2=point2.northing
        distance=math.sqrt(pow((x2-x1),2)+pow((y2-21),2))
        return distance

    def distance_to(self,lat2,lon2):
        R=6371.0 # radius of earth
        dlat=radians(lat2-self.lat)
        dlon=radians(lon2-self.lon)

        a = (
        sin(dlat / 2) ** 2
        + cos(radians(self.lat)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
        )
        c = 2 * atan2(sqrt(a), sqrt(1 - a))
        distance = R * c
        return distance

class PointObject(SpaceGeometry):
    def __init__(self,lat,lon,crs="EPSG:4326"):
        super().__init__(crs)
        self.lat=lat
        self.lon=lon
