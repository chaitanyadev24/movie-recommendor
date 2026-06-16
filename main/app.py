import streamlit as st
import pickle
import requests

movies_list = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))
movies_titles = movies_list['title'].values


def recommendMovie(movie):
    movie_index = movies_list[movies_list['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_index = sorted(list(enumerate(distances)), reverse=True, key = lambda x:x[1])[1:6]

    recommended_movie_names = []
    for i in movies_index:
        movie_id = movies_list.iloc[i[0]].movie_id
        recommended_movie_names.append(movies_list.iloc[i[0]].title)
    
    return recommended_movie_names


st.title("Movie Recommendation System")
selectedMovie = st.selectbox('List of movies', movies_titles)

if st.button("Recommend"):
    st.subheader("Recommended Movies:")
    recommended_movie_names = recommendMovie(selectedMovie)

    counter = 1
    for i in recommended_movie_names:
        st.write(f"{counter}: {i}")
        counter += 1
    