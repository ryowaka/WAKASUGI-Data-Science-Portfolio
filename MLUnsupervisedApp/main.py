import streamlit as st
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import silhouette_score
from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import linkage, dendrogram
from sklearn.decomposition import PCA



st.title("Unsupervised Machine Learning Streamlit App")

st.write("This app allows users to explore datasets using unsupervised machine learning methods.")


data_selection = st.selectbox(
    "Choose a dataset",
    ["NBA Player Stats", "Upload Your Own Dataset"]
)


if data_selection == "NBA Player Stats":
    df = pd.read_csv("MLUnsupervisedApp/data/nba_players.csv",
    sep = ";",
    encoding = "latin-1")
    df = df.drop_duplicates(subset="Player")

    st.subheader("Dataset Preview")
    st.dataframe(df)

    st.subheader("Feature Descriptions")

    st.write("""
    **General Statistics**
    - Age: Player's age
    - G: Games played
    - GS: Games started
    - MP: Minutes per game

    **Shooting Statistics**
    - FG: Field goals made per game
    - FGA: Field goal attempts per game
    - FG%: Field goal percentage
    - 3P: Three-pointers made per game
    - 3PA: Three-point attempts per game
    - 3P%: Three-point percentage
    - 2P: Two-pointers made per game
    - 2PA: Two-point attempts per game
    - 2P%: Two-point percentage
    - eFG%: Effective field goal percentage
    - FT: Free throws made per game
    - FTA: Free throw attempts per game
    - FT%: Free throw percentage

    **Other Statistics**
    - ORB: Offensive rebounds per game
    - DRB: Defensive rebounds per game
    - TRB: Total rebounds per game
    - AST: Assists per game
    - STL: Steals per game
    - BLK: Blocks per game
    - TOV: Turnovers per game
    - PF: Personal fouls per game
    - PTS: Points per game
    """)

else:
    uploaded_file = st.file_uploader("Upload Your CSV file", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        st.subheader("Dataset Preview")
        st.dataframe(df)
    else:
        st.warning("Please upload a CSV file to proceed.")
        st.stop()



st.subheader("Feature Selection")

numeric_columns = df.select_dtypes(include=["number"]).columns

selected_features = st.multiselect(
    "Choose features for unsupervised learning",
    numeric_columns
)

if len(selected_features) < 2:
    st.warning("Please select at least two features.")
    st.stop()



X = df[selected_features]
X = X.dropna()

if len(X) < 3:
    st.warning("Please provide at least three valid observations.")
    st.stop()

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)



st.subheader("Machine Learning Method")

method = st.selectbox(
    "Choose an unsupervised learning method",
    ["K-means Clustering", "Hierarchical Clustering", "PCA"])

if method == "K-means Clustering":
    ks = range(2, min(10, len(X) - 1) + 1)

    wcss = []
    silhouette_scores = []

    for i in ks:
        km = KMeans(n_clusters=i, random_state=42)
        km.fit(X_scaled)
        wcss.append(km.inertia_)
        labels = km.labels_

        if len(set(labels)) > 1:
            silhouette_scores.append(silhouette_score(X_scaled, labels))
        else:
            silhouette_scores.append(None)


    st.subheader("Elbow Method")

    fig, ax = plt.subplots()

    ax.plot(ks, wcss, marker="o")
    ax.set_xlabel("Number of Clusters")
    ax.set_ylabel("WCSS")

    st.pyplot(fig)

    st.write("The elbow point suggests a reasonable number of clusters where the decrease in WCSS starts to slow down.")


    st.subheader("Silhouette Score")

    fig, ax = plt.subplots()

    ax.plot(ks, silhouette_scores, marker="o")
    ax.set_xlabel("Number of Clusters")
    ax.set_ylabel("Silhouette Score")

    st.pyplot(fig)

    st.write("A higher silhouette score indicates that observations are more similar to their own cluster and more separated from other clusters.")

    st.subheader("K-means Clustering")

    k = st.slider("Number of clusters", 2, min(10, len(X)), 2)

    kmeans = KMeans(n_clusters=k, random_state=42)
    clusters = kmeans.fit_predict(X_scaled)

    results = X.copy()
    results["Cluster"] = clusters

    st.subheader("Clustering Results")
    st.dataframe(results)

    st.subheader("Cluster Visualization")

    x_axis = st.selectbox("X-axis", selected_features)
    y_axis = st.selectbox("Y-axis", selected_features, index=1)

    fig, ax = plt.subplots()

    sns.scatterplot(
        data=results,
        x=x_axis,
        y=y_axis,
        hue="Cluster",
        ax=ax
    )

    st.pyplot(fig)

    st.write("Each point represents an observation. Different colors represent different clusters identified by K-means.")

elif method == "Hierarchical Clustering":
    st.subheader("Hierarchical Clustering")

    st.subheader("Dendrogram")

    Z = linkage(X_scaled, method="ward")

    fig, ax = plt.subplots(figsize=(20, 7))

    dendrogram(Z, no_labels=True, ax=ax)

    ax.set_title("Hierarchical Clustering Dendrogram")
    ax.set_xlabel("Observations")
    ax.set_ylabel("Distance")

    st.pyplot(fig)

    st.write("The dendrogram shows how similar observations are gradually grouped together. Large vertical gaps between merges can help users choose the number of clusters.")


    k = st.slider("Number of clusters", 2, min(10, len(X)), 2)

    agg = AgglomerativeClustering(n_clusters=k, linkage="ward")
    cluster_labels = agg.fit_predict(X_scaled)

    results = X.copy()
    results["Cluster"] = cluster_labels

    st.subheader("Clustering Results")
    st.dataframe(results)

elif method == "PCA":
    st.subheader("Principal Component Analysis")

    n_components = st.selectbox(
        "Number of principal components",
        list(range(2, min(len(selected_features), len(X)) + 1))
    )

    pca = PCA(n_components=n_components)
    X_pca = pca.fit_transform(X_scaled)

    st.subheader("PCA Results")
    st.dataframe(X_pca)


    st.subheader("PCA Visualization")

    fig = plt.figure(figsize=(10, 7))

    plt.scatter(X_pca[:, 0], X_pca[:, 1])

    plt.xlabel("Principal Component 1")
    plt.ylabel("Principal Component 2")
    plt.title("PCA Scatterplot")
    plt.grid(True)

    st.pyplot(fig)

    st.write("PCA reduces the number of features while retaining as much variance as possible. This scatterplot shows the first two principal components.")