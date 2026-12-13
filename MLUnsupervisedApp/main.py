import streamlit as st
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns



st.title("Unsupervised Machine Learning Streamlit App")

st.write("This app allows users to explore datasets using unsupervised machine learning methods.")


data_selection = st.selectbox(
    "Chooose a dataset",
    ["NBA Player Stats", "Upload Your Own Dataset"]
)


if data_selection == "NBA Player Stats":
    df = pd.read_csv("MLUnsupervisedApp/data/nba_player_stats.csv",
    sep = ";",
    encoding = "latin-1")

    st.subheader("Dataset Preview")
    st.dataframe(df)

else:
    uploaded_file = st.file_uploader("Upload Your CSV file", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        st.subheader("Dataset Preview")
        st.dataframe(df)
    else:
        st.warning("Please upload a CSV file to proceed.")
        st.stop()



df = df.drop_duplicates(subset="Player")



st.subheader("Feature Selection")

numeric_columns = df.select_dtypes(include="number").columns.tolist()

selected_features = st.multiselect(
    "Choose features for unsupervised learning",
    numeric_columns
)

if len(selected_features) < 2:
    st.warning("Please select at least two features.")
    st.stop()



X = df[selected_features]
X = X.dropna()

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)



st.subheader("Machine Learning Method")

method = st.selectbox(
    "Choose an unsupervised learning method",
    ["K-means Clustering", "Hierarchical Clustering", "PCA"])

if method == "K-means Clustering":
    st.subheader("K-means Clustering")

    k = st.selectbox(
        "Number of clusters",
        list(range(2, min(10, len(X)) + 1))
    )

    model = KMeans(n_clusters=k, random_state=42, n_init=10)

    labels = model.fit_predict(X_scaled)

    results = X.copy()
    results["Cluster"] = labels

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
        palette="Set1",
        ax=ax
    )

    st.pyplot(fig)

    st.write("Each point represents an observation. Different colors represent different clusters identified by K-means.")