# Unsupervised Machine Learning Streamlit App

## Overview

I created a Streamlit app where users can explore datasets using K-means clustering, hierarchical clustering, and PCA. They can use the sample dataset or upload their own CSV file, select features, choose a method, and change its hyperparameters.

## Streamlit App

[Open the Unsupervised Machine Learning Streamlit App](https://wakasugi-data-science-portfolio-mgyqzuipty4rfqm6s3f8jp.streamlit.app/)

## Dataset

[NBA Player Stats Dataset (Kaggle)](https://www.kaggle.com/datasets/vivovinco/2023-2024-nba-player-stats)

This dataset contains NBA player statistics from the 2023-2024 season, such as points, assists, rebounds, and shooting percentages.

Users can select which statistics to use for their analysis or upload their own dataset.

## How to Run Locally

1. Clone this repository.
2. Open the repository folder in VS Code.
3. Install the libraries:
   `pip install -r MLUnsupervisedApp/requirements.txt`
4. Run the app:
   `streamlit run MLUnsupervisedApp/main.py`

## Libraries

- pandas (3.0.5)
- seaborn (0.13.2)
- matplotlib (3.11.1)
- streamlit (1.63.0)
- scikit-learn (1.9.1)
- scipy (1.18.1)

## Machine Learning Models

I used three unsupervised learning methods that we learned in class:

- **K-means Clustering:** Users can change the number of clusters and use the elbow method and silhouette scores to choose the number of clusters.
- **Hierarchical Clustering:** Users can explore the dendrogram using Ward linkage and change the number of clusters.
- **PCA:** Users can change the number of principal components and visualize the first two components in a scatterplot.

I used StandardScaler to standardize the selected features before applying each method.

## References

- Week 12_1 In-Class Notebook
- Week 12_2 In-Class Notebook
- [Streamlit Cheat-Sheet](https://cheat-sheet.streamlit.app/)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [Scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)