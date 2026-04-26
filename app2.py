# import streamlit as st
# import pickle
# import pandas as pd
#
#
#
# movies_list = pickle.load(open('movies.pkl','rb'))
# movies_list = movies_list['title'].values
# st.title('Movie Recommender System')
#
# def recommend(movie) :
#     movie_index = movies_list[movies_list['title'] == movie].index[0]
#     distances = similarity[movie_index]
#     movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
#
#     for i in movies_list:
#         print(movies_list.iloc[i[0]].title)
#     return
#
# selected_movie_name = st.selectbox('Choose Your Favourite  Movie',movies_list)
#
# if st.button('recommend') :
#     recommend(selected_movie_name)
#     st.write(selected_movie_name)

import streamlit as st
import pickle
import pandas as pd

# Load data
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title('Movie Recommender System')

# Recommendation function
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies


# Dropdown
selected_movie_name = st.selectbox(
    'Choose Your Favourite Movie',
    movies['title'].values
)

# Button
if st.button('Recommend'):
    recommendations = recommend(selected_movie_name)
    for movie in recommendations:
        st.write(movie)