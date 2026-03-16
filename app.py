import streamlit as st
import pandas as pd
from recommendation import recommend
movies = pd.read_csv("movies.csv")

st.title("🎬 Movie Recommendation System")

st.write("Select a movie to get recommendations")

movie_list = movies['title'].values

selected_movie = st.selectbox("Select Movie", movie_list)

if st.button("Recommend"):

    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies")

    for movie in recommendations:
        st.write(movie)