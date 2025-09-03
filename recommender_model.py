
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


df = pd.read_csv("movies.csv")
df.columns = df.columns.str.strip()
print("First 5 rows of the dataset:")
print(df.head())


required_columns = {"user_id", "movie_title", "rating"}
if not required_columns.issubset(df.columns):
    raise ValueError(f"Dataset must contain columns: {required_columns}")


print("\nCreating User-Item Matrix...")
user_item_matrix = df.pivot_table(index="user_id", columns="movie_title", values="rating")
print(user_item_matrix.head())


print("\nApplying Collaborative Filtering...")
matrix_filled = user_item_matrix.fillna(0)
similarity_matrix = cosine_similarity(matrix_filled)
print("\nUser Similarity Matrix:")
print(similarity_matrix)


user_index = 0
similar_users = similarity_matrix[user_index]
most_similar_user = np.argsort(similar_users)[-2]
recommended_movies_collab = user_item_matrix.iloc[most_similar_user].dropna().index.tolist()

print(f"\nCollaborative Recommendations for User 1: {recommended_movies_collab}")


print("\n---- Reflection ----")
print("Collaborative filtering bases recommendations on user similarities, "
      "without needing movie metadata like genre.")
print("It's effective when there is enough user rating data, but may struggle with new users or items (cold-start problem).")
