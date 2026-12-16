# Unsupervised Machine Learning Streamlit App


# 🧠 Unsupervised Machine Learning Streamlit App

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)

## Overview

This app allows users to explore NBA player statistics or their own datasets using unsupervised machine learning.

Users can:
- Choose a dataset or upload their own CSV file
- Select features for analysis
- Explore data using K-means clustering, hierarchical clustering, and PCA
- Adjust hyperparameters and visualize the results

The selected features are standardized before applying each method.

## Preview
<img src="Screenshot 2026-12-16 at 2.19.23 AM.png" width="500" alt="K-means Clustering">
<img src="Screenshot 2026-12-16 at 2.23.23 AM.png" width="500" alt="Cluster Visualization">

## Instructions

1. Clone this repository.

2. Navigate to the WAKASUGI-Data-Science-Portfolio folder.

3. Install the required libraries.

4. Run the Streamlit app.
`streamlit run MLUnsupervisedApp/main.py`

5. Choose a dataset, select features, and choose a machine learning method.

## Libraries

- Streamlit (1.63.0)
- Pandas (3.0.5)
- Scikit-learn (1.9.1)
- Matplotlib (3.11.1)
- Seaborn (0.13.2)
- SciPy (1.18.1)

## Machine Learning Methods

### K-means Clustering

Groups similar observations into clusters. Users can change the number of clusters and use the elbow method and silhouette scores to decide how many clusters to create.

### Hierarchical Clustering

Groups similar observations using Ward linkage. Users can explore the dendrogram and change the number of clusters.

### PCA

Reduces the number of features while retaining as much variance as possible. Users can change the number of principal components and visualize the first two components in a scatterplot.

## Links

- [Streamlit App](https://wakasugi-data-science-portfolio-mgyqzuipty4rfqm6s3f8jp.streamlit.app/)
- [NBA Player Stats Dataset](https://www.kaggle.com/datasets/vivovinco/2023-2024-nba-player-stats)

## References

- Week 12_1 In-Class Notebook
- Week 12_2 In-Class Notebook
- [Streamlit Cheat Sheet](https://cheat-sheet.streamlit.app/)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [Streamlit Documentation](https://docs.streamlit.io/)