 
import streamlit as st
import pickle

# Load saved movie data
movies = pickle.load(open('movies.pkl', 'rb'))

top10 = pickle.load(open('top10.pkl', 'rb'))

# Recommendation function
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    recommended_movies = []

    for i in top10[movie_index][:5]:
        recommended_movies.append(movies.iloc[i].title)

    return recommended_movies

    


# Streamlit application
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬"
)

st.title("🎬 Movie Recommendation System")

st.write("Find movies similar to your favourite movie!")

selected_movie = st.selectbox(
    "Select a movie:",
    movies['title'].values
)

if st.button("Recommend Movies"):

    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies:")

    for movie in recommendations:
        st.write("🍿", movie)
