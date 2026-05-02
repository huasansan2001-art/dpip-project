import os
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler, LabelEncoder
import utils

class PCAAnalyzer:

    def __init__(self, tracks_df: pd.DataFrame, features_df: pd.DataFrame):
        self.tracks = tracks_df
        self.features = features_df
        self.X_raw = None
        self.X_pca = None
        self.y_encoded = None
        self.pca_model = None
        self.labels = None
        self.genre_names = None

    def preprocess_data(self, subset='small', genres=['Instrumental', 'Hip-Hop'], feature_type='mfcc'):
        mask_subset = self.tracks['set', 'subset'] <= subset
        mask_genres = self.tracks['track', 'genre_top'].isin(genres)
        mask = mask_subset & mask_genres

        self.X_raw = self.features.loc[mask, feature_type]
        self.labels = self.tracks.loc[mask, ('track', 'genre_top')]

        if self.X_raw.isnull().values.any():
            valid_indices = self.X_raw.dropna().index
            self.X_raw = self.X_raw.loc[valid_indices]
            self.labels = self.labels.loc[valid_indices]

        le = LabelEncoder()
        self.y_encoded = le.fit_transform(self.labels)
        self.genre_names = le.classes_

        return self.X_raw, self.y_encoded

    def run_pca(self, n_components=2, standardize=True):
        if self.X_raw is None:
            raise ValueError("Data has not been preprocessed. Call preprocess_data() first.")

        X = self.X_raw.values
        if standardize:
            X = StandardScaler().fit_transform(X)

        self.pca_model = PCA(n_components=n_components)
        self.X_pca = self.pca_model.fit_transform(X)

        return self.X_pca

    def get_explained_variance_ratio(self):
        if self.pca_model is None:
            return None
        return self.pca_model.explained_variance_ratio_

if __name__ == "__main__":
    try:
        tracks = utils.load('data/fma_metadata/tracks.csv')
        features = utils.load('data/fma_metadata/features.csv')
        
        analyzer = PCAAnalyzer(tracks, features)
        analyzer.preprocess_data(subset='small', genres=['Instrumental', 'Hip-Hop'], feature_type='mfcc')
        analyzer.run_pca(n_components=2, standardize=True)
        
        print("Explained Variance Ratio:", analyzer.get_explained_variance_ratio())
        
    except FileNotFoundError:
        print("Data files not found. Please ensure the data directory is correctly set up.")
    except Exception as e:
        print(f"An error occurred: {e}")
