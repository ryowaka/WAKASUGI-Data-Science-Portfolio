
# 🤖 Machine Learning Streamlit App

## 👀 Overview

This app allows users to train and evaluate machine learning models using mobile price data or their own datasets.

Users can:
- Choose a dataset or upload their own CSV file
- Select the target variable
- Choose between KNN and Decision Tree models
- Adjust hyperparameters and evaluate model performance

## Preview
<img src="Screenshot 2026-12-16 at 2.41.45 AM.png" width="500" alt="Screenshot 1">
<img src="Screenshot 2026-12-16 at 2.42.11 AM.png" width="500" alt="Screenshot 2">

## 👨‍🏫 Instructions

1. Clone this repository.
2. Open the repository folder in VS Code.
3. Install the required libraries.
4. Run the Streamlit app.
   `streamlit run MLStreamlitApp/main.py`
5. Choose a dataset, select the target variable, and choose a machine learning model.

## 📚 Libraries

- pandas (3.0.5)
- seaborn (0.13.2)
- matplotlib (3.11.1)
- streamlit (1.63.0)
- scikit-learn (1.9.1)

## ⚙️ Machine Learning Methods

### K-Nearest Neighbors (KNN)

Users can adjust the number of neighbors. I used StandardScaler to standardize the features before training the model.

### Decision Tree

Users can adjust the maximum depth and minimum samples split.

The dataset is split into 80% training data and 20% testing data. Model performance is evaluated using accuracy, a classification report, and a confusion matrix.

## 🔗 Links

- [Streamlit App](https://wakasugi-ml-app.streamlit.app/)
- [Mobile Price Classification Dataset](https://www.kaggle.com/datasets/iabhishekofficial/mobile-price-classification)

## References

- [Streamlit Cheat Sheet](https://cheat-sheet.streamlit.app/)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)