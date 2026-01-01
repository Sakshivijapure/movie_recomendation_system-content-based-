import pandas as pd
import pickle

def recommend(movie_name, top_n=5):
    movies = pd.read_csv("data/processed/movies_processed.csv")
    similarity = pickle.load(open("data/processed/similarity.pkl", "rb"))

    movie_index = movies[movies['title'] == movie_name].index[0]

    distances = similarity[movie_index]
    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:top_n+1]

    recommendations = []
    for i in movie_list:
        recommendations.append(movies.iloc[i[0]].title)

    return recommendations


if __name__ == "__main__":
    print(recommend("Avatar"))
