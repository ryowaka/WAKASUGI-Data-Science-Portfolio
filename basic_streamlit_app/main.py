import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

st.title("Palmer's Penguins Dataset Exploration")
st.markdown("""
This app explores:
- **Data Validation:** Checking data types, data characteristics, and basic consistency.
- **Visualization:** Using scatterplots and boxplots to compare the physical characteristics of different penguin species.
""")

# Read the Palmer's Penguins dataset from a CSV file
df = pd.read_csv("basic_streamlit_app/data/penguins.csv")

# Display Dataset Overview
st.subheader("Dataset Overview")
st.write("Number of observations:", df.shape[0])
st.write("Number of variables:", df.shape[1])

# Display Summary Statistics
st.subheader("**Summary Statistics**")
st.dataframe(df.describe())

# Display Missing Values
st.subheader("Missing Values")
st.dataframe(df.isnull().sum().rename("Missing Count"))

# Display Data Types
st.subheader("Data Types")
st.dataframe(df.dtypes.rename("Data Type"))

# Scatterplot
st.subheader("Relationship Between Penguin Features")

features = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]

x_feature = st.selectbox("Choose the X-axis", features, index=2)
y_feature = st.selectbox("Choose the Y-axis", features, index=3)

fig, ax = plt.subplots()

sns.scatterplot(data=df, x=x_feature, y=y_feature, hue="species", ax=ax)

ax.set_title(f"{y_feature} vs. {x_feature}")
ax.set_xlabel(x_feature)
ax.set_ylabel(y_feature)
ax.grid(alpha=0.3)

st.pyplot(fig)

# Display a boxplot comparing the distributions of a selected feature across species
feature = st.selectbox("Choose a feature to compare", features)

st.subheader(f"{feature} by Species")

fig, ax = plt.subplots()

sns.boxplot(data=df, x=feature, y="species", ax=ax)

ax.set_title(f"Distribution of {feature} by Species")
ax.set_xlabel(feature)
ax.set_ylabel("Species")
ax.grid(alpha=0.3)

st.pyplot(fig)

# Display a dataframe of the selected species
species = st.selectbox("Choose a species to explore", df["species"].dropna().unique())

species_data = df[df["species"] == species]

st.subheader(f"Data for {species}")
st.write("Number of observations:", species_data.shape[0])
st.dataframe(species_data)

st.subheader(f"Summary Statistics for {species}")
st.dataframe(species_data.describe())