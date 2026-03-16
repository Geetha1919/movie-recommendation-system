import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv("movies.csv")

features = ['genres','keywords','tagline','cast','director']

for feature in features:
    movies[feature] = movies[feature].fillna('')

combined_features = movies['genres'] + " " + movies['keywords'] + " " + movies['tagline'] + " " + movies['cast'] + " " + movies['director']

vectorizer = CountVectorizer()
feature_vectors = vectorizer.fit_transform(combined_features)

similarity = cosine_similarity(feature_vectors)


def recommend(movie_name):

    movie_index = movies[movies.title.str.lower() == movie_name.lower()].index

    if len(movie_index) == 0:
        return ["Movie not found"]

    movie_index = movie_index[0]

    similarity_scores = list(enumerate(similarity[movie_index]))
    sorted_movies = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

    recommended_movies = []

    for i in sorted_movies[1:10]:
        title = movies.iloc[i[0]].title

        if title not in recommended_movies:
            recommended_movies.append(title)

        if len(recommended_movies) == 5:
            break

    return recommended_movies