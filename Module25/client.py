import os
import requests
import streamlit as st
from streamlit import success
from yt_dlp.utils import value



st.set_page_config(page_title='Movies',layout='wide',page_icon='')
st.title("Movies ")

with st.sidebar:
    st.header("API Configuration")
    api_url=st.text_input("FastAPI base URL",value='http://127.0.0.1:8000').strip().rstrip("/")


    operation=st.radio('operation',['View all movies','Find a movie',"Add a new movie","Update a movie","Delete a movie"])

def api_request(method,endpoint,payload=None):
    if not api_url:
        st.error("Please provide a valid API URL in the sidebar.")
        return False,None

    response=requests.request(method=method,url=f"{api_url}{endpoint}",json=payload)

    try:
        data=response.json()
    except ValueError as e:
        data=response.text
    return True,data

def movie_fields(prefix):
    title=st.text_input("Title",key=f"{prefix}_title")
    director=st.text_input("Director",key=f"{prefix}_director")
    genre=st.text_input("Genre",key=f"{prefix}_genre")
    year_of_release=st.number_input("Year of Release",key=f"{prefix}_year", min=1995,max=2026,value=2021,step=1)

    return {'title':title.strip(),'director':director.strip(),'genre':genre.strip(),'year_of_release':int(year),}

def is_valid_movie(payload):
    if not all(payload[field] for field in ('title','director','genre','year_of_release')):
        st.warning("All fields are required.")
        return False
    else:
        return True

if operation=='View all movies':
    st.subheader("All Movies")
    st.button("Refresh")
    with st.spinner("Loading Movies..."):
        success,movies=api_request('GET','/movies/')
        if success:
            if not movies:
                st.info("No movies found in the database.")
            else:
                st.dataframe(movies,use_container_width=True,hide_index=True)
                st.caption(f"{len(movies)} movies found.")

elif operation=='Find a movie':
    st.subheader("Find a Movie by ID")
    with st.form("find_movie_form"):
        movie_id=st.number_input("Movie ID", min=1,step=1,key='movie_id_field')
        submitted=st.form_submit_button("Find Movie")

    if submitted:
        success,movie=api_request('GET',f"/movie/{movie_id}")
        if success:
            if movie is None:
                st.info("No movie found with the provided ID.")
            else:
                st.dataframe([movie],use_container_width=True,hide_index=True)

elif operation=="Add a Movie":
    st.subheader("Add a New Movie")
    with st.form("add_movie_form"):
        payload=movie_fields('add')
        submitted=st.form_submit_button("Create Movie")

        if submitted and is_valid_movie(payload):
            success,result=api_request("POST","/movies/",payload)
            if success:
                st.success(f"Movie created with ID {int(result)} created succesfully.")

elif operation=='Update Movie':
    st.subheader("Update a movie")
    st.caption("Enter the movie id and all replacement vaalues")

    with st.form("update_movie_form"):
        movie_id=st.number_input("Movie ID", min=1,step=1,key='update_movie_id')
        payload=movie_fields('update')
        submitted=st.form_submit_button("Update Movie")

    if submitted and is_valid_movie(payload):
            payload['id']=int(movie_id)

            success,result=api_request("PUT",f"/movies/{movie_id}",payload)
            if success:
                st.success(result)
            else:
                st.warning("something went wrong")

elif operation=='Delete Movie':
    st.subheader("Delete a movie")
    with st.form("delete_movie_form"):
        movie_id=st.number_input("Movie ID", min=1,step=1,key='delete_movie_id')
        submitted=st.form_submit_button("Delete Movie")

    if submitted:
        success,result=api_request("DELETE",f"/movie/{movie_id}")
        if success:
            st.success(result)
        else:
            st.warning("something went wrong")

