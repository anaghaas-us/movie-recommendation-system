import streamlit as st
import pandas as pd
import requests
import pickle

# Load the processed data and similarity matrix
with open('movie_data.pkl', 'rb') as file:
    movies, cosine_sim = pickle.load(file)

# Function to get more candidate recommendations
def get_recommendations(title, cosine_sim=cosine_sim, n=30):
    idx = movies[movies['title'] == title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    # skip selected movie itself
    sim_scores = sim_scores[1:n+1]
    movie_indices = [i[0] for i in sim_scores]

    return movies[['title', 'movie_id']].iloc[movie_indices]

# Cache poster fetch results
@st.cache_data(show_spinner=False)
def fetch_poster(movie_id):
    api_key = '7b995d3c6fd91a2284b4ad8cb390c7b8'
    url = f'https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US'

    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers, timeout=5)
        response.raise_for_status()
        data = response.json()

        poster_path = data.get('poster_path')
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"
        return None

    except requests.exceptions.RequestException:
        return None

# Streamlit UI
st.title("🎬 Movie Recommendation System")

selected_movie = st.selectbox("Select a movie:", movies['title'].values)

if st.button("Recommend"):
    with st.spinner("Fetching recommendations..."):
        recommendations = get_recommendations(selected_movie, n=30)
        valid_movies = []

        for _, row in recommendations.iterrows():
            movie_title = row['title']
            movie_id = row['movie_id']

            poster_url = fetch_poster(movie_id)

            if poster_url:
                valid_movies.append((movie_title, poster_url))

            if len(valid_movies) == 10:
                break

    if valid_movies:
        st.subheader("Top 10 Recommended Movies")

        for i in range(0, len(valid_movies), 5):
            cols = st.columns(5)
            for col, movie in zip(cols, valid_movies[i:i+5]):
                movie_title, poster_url = movie
                with col:
                    st.image(poster_url, width=130)
                    st.caption(movie_title)
    else:
        st.error("No posters could be fetched. Please try again.")