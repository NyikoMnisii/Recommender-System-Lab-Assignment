# Recommender System Lab Assignment

---

## Project Overview

This project demonstrates the implementation of a **Collaborative Filtering** based Recommender System using user-movie ratings.

- **Input:** A dataset of user ratings for movies (`movies.csv`)
- **Output:** Personalized movie recommendations using user similarity

Collaborative Filtering is used to recommend movies to a user based on other users with similar preferences.

---

##Dataset Description

The dataset used (`movies.csv`) contains:

| Column Name | Description                   |
|-------------|-------------------------------|
| `user_id`   | Unique ID for each user       |
| `movie_title` | Title of the movie           |
| `rating`    | Rating given by the user (1–5) |

Creating User-Item Matrix...

movie_title  Grumpier Old Men   Jumanji  Toy  Story 
user_id                                             
1                          NaN      3.0          5.0
2                          5.0      NaN          4.0
3                          NaN      4.0          NaN

Applying Collaborative Filtering...

User Similarity Matrix:
[[1.         0.53567158 0.51449576]
 [0.53567158 1.         0.        ]
 [0.51449576 0.         1.        ]]

Collaborative Recommendations for User 1: ['Grumpier Old Men']


