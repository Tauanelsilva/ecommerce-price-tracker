<div align="center">

# 📊 E-Commerce Price Tracker & Analytics Dashboard

**Python Data Engineering & Analytics Pipeline**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=flat-square&logo=sqlite&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-000000?style=flat-square)

*A professional, automated Data Engineering project that extracts, stores, and visualizes e-commerce product data.*

</div>

---

## 📋 About The Project

This project demonstrates a complete **ETL (Extract, Transform, Load)** pipeline and Data Visualization dashboard. It is designed to track product prices, ratings, and availability from an e-commerce platform and present the insights in an interactive web application.

### ✨ Features
- **Automated Web Scraping**: Uses `requests` and `BeautifulSoup4` to parse HTML and extract product data accurately.
- **Relational Database**: Stores historical pricing and availability data locally using `SQLite`.
- **Interactive Dashboard**: A clean, responsive web interface built with `Streamlit` to visualize metrics, price distributions, and raw data filtering.
- **Data Analysis**: Integrates `Pandas` for robust data manipulation and metric calculations.

---

## 🏗️ Architecture

```mermaid
graph LR
    A[E-Commerce Website] -->|Scraping| B(scraper.py)
    B -->|Clean & Format| C[(SQLite DB)]
    C -->|SQL Queries| D[dashboard.py]
    D -->|Visualize| E[Streamlit Web UI]
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Tauanelsilva/ecommerce-price-tracker.git
   cd ecommerce-price-tracker
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Data Extractor (Scraper)**
   *This will collect the data and build the local SQLite database.*
   ```bash
   python scraper.py
   ```

4. **Launch the Analytics Dashboard**
   ```bash
   streamlit run dashboard.py
   ```
   The dashboard will open automatically in your browser at `http://localhost:8501`.

---

## 💻 Tech Stack Highlights

- **Backend / ETL:** Python, Requests, BeautifulSoup4
- **Database:** SQLite3
- **Data Science / BI:** Pandas, Streamlit

---

## 👩‍💻 Author

**Tauane Luísa Silva** — Computer Engineering Student  
[LinkedIn](https://linkedin.com/in/tauane-silva) | [GitHub](https://github.com/Tauanelsilva)
