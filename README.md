
# 🚗 Car Price Prediction App

A Machine Learning based web application that predicts the resale value of used cars using different vehicle attributes. The project is built using ExtraTreesRegressor and deployed with Streamlit.

## 📌 Project Overview

This project helps users estimate the selling price of a used car by entering details such as:

- Present Price
- Driven Kilometers
- Number of Previous Owners
- Car Age
- Fuel Type
- Seller Type
- Transmission Type

The model analyzes these inputs and predicts the expected resale value of the car.

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- ExtraTreesRegressor
- Streamlit
- Pickle

---

## 📊 Model Performance

| Metric | Score |
|----------|----------|
| R² Score | 94.88% |
| MAE | 0.116 |
| MSE | 0.033 |

Target variable was transformed using Log Transformation to improve prediction accuracy and reduce skewness.

---

## 📂 Features

✅ User-friendly Streamlit Interface

✅ Real-time Car Price Prediction

✅ ExtraTrees Regressor Model

✅ Log Transformed Target Variable

✅ Clean and Professional UI

✅ Fast and Accurate Predictions

---

## 🚀 How To Run

### Clone Repository

```bash
git clone https://github.com/Raj-vishwakarma12/car-price-predictor.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## 📈 Input Parameters

- Present Price (Lakhs)
- Driven Kilometers
- Owner
- Car Age
- Fuel Type
- Seller Type
- Transmission Type

---

## 👨‍💻 Developer

Raj Vishwakarma

B.Tech CSE (3rd Year)

Machine Learning & Data Science Enthusiast

---

⭐ If you like this project, don't forget to star the repository.
