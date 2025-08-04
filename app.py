import pandas as pd
import numpy as np

# Load the dataset
ratings = pd.read_csv('- https://grouplens.org/datasets/movielens/')

# Create a user-item interaction matrix
interaction_matrix = ratings.pivot(index='userId', columns='movieId', values='rating').fillna(0)

# Normalize the interaction matrix by subtracting mean user ratings
user_ratings_mean = np.mean(interaction_matrix, axis=1)
interaction_matrix_normalized = interaction_matrix.sub(user_ratings_mean, axis=0)
