import streamlit as st
import pickle
import pandas as pd
import requests

# TMDB CONFIG
API_KEY = "8f903f1c178d4216ca0b920441509cc7"
TMDB_MOVIE_URL = "https://api.themoviedb.org/3/movie/"
TMDB_IMAGE_URL = "https://image.tmdb.org/t/p/w500"


# FETCH POSTER
def fetch_poster(movie_id):
    url = f"{TMDB_MOVIE_URL}{movie_id}"
    params = {
        "api_key": API_KEY,
        "language": "en-US"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if data.get("poster_path"):
        return TMDB_IMAGE_URL + data["poster_path"]
    else:
        return None


# RECOMMEND FUNCTION
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movies_list:
        tmdb_id = movies.iloc[i[0]].movie_id  # ✅ CORRECT TMDB ID
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(tmdb_id))

    return recommended_movies, recommended_movies_posters


# LOAD DATA
movies_dict = pickle.load(open("movies_dict.pkl", "rb"))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open("similarity.pkl", "rb"))


# STREAMLIT UI

st.set_page_config(page_title="Movie Recommender", layout="wide")
st.title("Movie Recommender System")

selected_movie_name = st.selectbox(
    "Select a movie",
    movies["title"].values
)

if st.button("Recommend"):
    names, posters = recommend(selected_movie_name)

    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.subheader(names[i])
            if posters[i]:
                st.image(posters[i])
            else:
                st.write("Poster not available")
