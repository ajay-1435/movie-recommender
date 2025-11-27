import pandas as pd
# Load ratings and movie details

import streamlit as st

ratings = pd.read_csv("ratings.csv")
movies = pd.read_csv("movies.csv")
# Merge ratings with movie titles
data = pd.merge(ratings, movies, on="movieId")

# Create user-movie ratings matrix
user_movie_matrix = data.pivot_table(index='userId', columns='title', values='rating')

# Choose a target movie
target_movie = "Toy Story (1995)"

# Get ratings for that movie
target_ratings = user_movie_matrix[target_movie]

# Compute correlation with other movies
similar_movies = user_movie_matrix.corrwith(target_ratings)

# Clean and sort
corr_df = pd.DataFrame(similar_movies, columns=['Correlation'])
corr_df.dropna(inplace=True)
corr_df = corr_df.sort_values('Correlation', ascending=False)

st.title("🎬 Movie Similarity Recommender")

# Dropdown to select a movie
movie_list = user_movie_matrix.columns.tolist()
selected_movie = st.selectbox("Choose a movie you like:", movie_list)

# Recommend button
if st.button("Recommend"):
    target_ratings = user_movie_matrix[selected_movie]
    similar_movies = user_movie_matrix.corrwith(target_ratings)
    corr_df = pd.DataFrame(similar_movies, columns=['Correlation'])
    corr_df.dropna(inplace=True)
    corr_df = corr_df.sort_values('Correlation', ascending=False)
    top_recommendations = corr_df.head(10).reset_index()

    st.subheader("Top Recommendations:")
    for i, row in top_recommendations.iterrows():
        st.write(f"{i+1}. {row['title']} (Similarity: {row['Correlation']:.2f})")