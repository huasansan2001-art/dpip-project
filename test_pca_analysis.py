import unittest
import pandas as pd
import numpy as np
from pca_analysis import PCAAnalyzer
from visualizer import Visualizer
from unittest.mock import patch

class TestPCA(unittest.TestCase):

    def setUp(self):
        tracks_data = {
            ('set', 'subset'): ['small', 'small', 'medium', 'small'],
            ('track', 'genre_top'): ['Instrumental', 'Hip-Hop', 'Instrumental', 'Hip-Hop']
        }
        self.tracks_df = pd.DataFrame(tracks_data, index=[1, 2, 3, 4])
        
        SUBSETS = ('small', 'medium', 'large')
        self.tracks_df[('set', 'subset')] = self.tracks_df[('set', 'subset')].astype(
            pd.CategoricalDtype(categories=SUBSETS, ordered=True))
        
        features_data = {
            ('mfcc', '01'): [0.1, 0.5, 0.2, 0.6],
            ('mfcc', '02'): [0.2, 0.4, 0.3, 0.7],
            ('mfcc', '03'): [0.3, 0.3, 0.4, 0.8]
        }
        self.features_df = pd.DataFrame(features_data, index=[1, 2, 3, 4])
        
        self.analyzer = PCAAnalyzer(self.tracks_df, self.features_df)

    def test_initialization(self):
        self.assertEqual(len(self.analyzer.tracks), 4)
        self.assertEqual(len(self.analyzer.features), 4)

    def test_preprocess_data(self):
        X_raw, y_encoded = self.analyzer.preprocess_data(subset='small', genres=['Instrumental', 'Hip-Hop'])
        self.assertEqual(len(X_raw), 3)
        self.assertEqual(len(y_encoded), 3)

    def test_run_pca(self):
        self.analyzer.preprocess_data(subset='small', genres=['Instrumental', 'Hip-Hop'])
        X_pca = self.analyzer.run_pca(n_components=2, standardize=True)
        self.assertEqual(X_pca.shape, (3, 2))

    def test_explained_variance_ratio(self):
        self.analyzer.preprocess_data(subset='small', genres=['Instrumental', 'Hip-Hop'])
        self.analyzer.run_pca(n_components=2)
        var_ratio = self.analyzer.get_explained_variance_ratio()
        self.assertEqual(len(var_ratio), 2)

    def test_handling_nans(self):
        self.features_df.loc[2, ('mfcc', '01')] = np.nan
        analyzer = PCAAnalyzer(self.tracks_df, self.features_df)
        X_raw, _ = analyzer.preprocess_data(subset='small', genres=['Instrumental', 'Hip-Hop'])
        self.assertEqual(len(X_raw), 2)

    @patch('matplotlib.pyplot.show')
    def test_visualizer(self, mock_show):
        self.analyzer.preprocess_data(subset='small', genres=['Instrumental', 'Hip-Hop'])
        X_pca = self.analyzer.run_pca(n_components=2)
        var_ratio = self.analyzer.get_explained_variance_ratio()
        
        Visualizer.plot_pca_results(
            X_pca, 
            self.analyzer.y_encoded, 
            self.analyzer.genre_names, 
            var_ratio
        )
        mock_show.assert_called_once()

if __name__ == '__main__':
    unittest.main()
