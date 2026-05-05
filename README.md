# 🚗 End-to-End Renault Megane Price Predictor

This project is an end-to-end Machine Learning pipeline that predicts the market value of used Renault Megane cars. It covers the entire data science lifecycle: from web scraping to data preprocessing, model training, and web deployment.

## 🎯 Project Overview

Instead of using pre-made datasets (like Kaggle), this project relies on real-world, real-time data gathered directly from the web.
1. **Data Gathering:** Scraped used car listings (Model, Year, Mileage, Price) using BeautifulSoup.
2. **Data Preprocessing & EDA:** Cleaned text data, handled missing values, and applied One-Hot Encoding for categorical variables.
3. **Machine Learning:** Trained a Multiple Linear Regression model to understand the relationship between car features and market price.
4. **Deployment:** Built an interactive web application using Streamlit.

## 📁 Project Structure

* `scraping.py`: The web scraper script that collects data and handles rate-limiting/pagination.
* `model_egitimi.py`: The ML pipeline that cleans data, engineers features, trains the regression model, and exports the `.joblib` files.
* `app.py`: The Streamlit web application interface for real-time predictions.
* `requirements.txt`: List of dependencies required to run the project.

## 🛠️ Tech Stack

* **Language:** Python
* **Web Scraping:** `requests`, `BeautifulSoup`
* **Data Manipulation:** `pandas`, `numpy`
* **Machine Learning:** `scikit-learn`
* **Deployment:** `Streamlit`, `joblib`

## 🚀 How to Run Locally

1. Clone this repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/megane-price-predictor.git](https://github.com/YOUR_USERNAME/megane-price-predictor.git)
