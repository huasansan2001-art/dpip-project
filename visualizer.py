import matplotlib.pyplot as plt

class Visualizer:

    @staticmethod
    def plot_pca_results(X_pca, y_encoded, genre_names, explained_variance_ratio, title='PCA Analysis of FMA Features', figsize=(12, 6)):
        plt.figure(figsize=figsize)
        scatter = plt.scatter(X_pca[:, 0], X_pca[:, 1], 
                             c=y_encoded, cmap='RdYlBu', alpha=0.6, edgecolors='w')
        
        plt.xlabel(f'Principal Component 1 ({explained_variance_ratio[0]:.2%} variance)')
        plt.ylabel(f'Principal Component 2 ({explained_variance_ratio[1]:.2%} variance)')
        plt.title(title)
        
        handles, labels = scatter.legend_elements()
        plt.legend(handles, genre_names, title="Genres", loc='best')
        
        plt.grid(True, linestyle='--', alpha=0.5)
        plt.tight_layout()
        plt.show()
