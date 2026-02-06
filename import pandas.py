import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Movie dataset
data = {
    'movie': ['Inception', 'Interstellar', 'The Dark Knight', 'Avengers', 'Titanic'],
    'genre': ['Sci-Fi Thriller', 'Sci-Fi Drama', 'Action Thriller', 'Action Sci-Fi', 'Romance Drama']
}

df = pd.DataFrame(data)

# Convert genre text into numerical form
cv = CountVectorizer()
genre_matrix = cv.fit_transform(df['genre'])

# Calculate similarity
similarity = cosine_similarity(genre_matrix)

# Recommendation function
def recommend(movie_name):
    index = df[df['movie'] == movie_name].index[0]
    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print("Recommended movies:")
    for i in scores[1:4]:
        print(df.iloc[i[0]].movie)

# Example usage
recommend("Inception")
