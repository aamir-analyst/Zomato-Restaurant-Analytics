# 🍽️ Zomato Restaurant Analytics Dashboard

An end-to-end **Data Analytics Project** that collects restaurant data from **Zomato** using Selenium, processes it with **Python & Pandas**, stores it in **MySQL**, and visualizes business insights through an **interactive Power BI dashboard**.

---

## 📌 Project Overview

This project demonstrates the complete Data Analytics workflow from data collection to business visualization.

### Workflow

- 🌐 Web Scraping using Selenium
- 🧹 Data Cleaning using Pandas
- 📊 Exploratory Data Analysis (EDA)
- 🗄️ Data Storage using MySQL
- 📈 Interactive Dashboard using Power BI

The dashboard provides valuable insights into restaurant ratings, city-wise restaurant distribution, and top-rated restaurants.

---

# 🚀 Tech Stack

| Category | Technology |
|------------|------------|
| Programming Language | Python |
| Web Scraping | Selenium |
| Data Processing | Pandas, NumPy |
| Database | MySQL |
| Data Visualization | Power BI |
| Version Control | Git & GitHub |

---

# 🔄 Project Workflow

```text
Zomato Website
        │
        ▼
 Selenium Web Scraping
        │
        ▼
Restaurant Links
        │
        ▼
Restaurant Details Scraping
        │
        ▼
Raw Dataset (CSV)
        │
        ▼
Data Cleaning (Pandas)
        │
        ▼
Exploratory Data Analysis
        │
        ▼
MySQL Database
        │
        ▼
Power BI Dashboard
```

---

# 📂 Project Structure

```text
Zomato-Restaurant-Analytics/
│
├── dashboards/
│   └── zomato_dashboard.pbix
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── images/
│   └── dashboard.png
│
├── reports/
│
├── scripts/
│   ├── links_scraper.py
│   ├── details_scraper.py
│   ├── merge_batches.py
│   ├── cleaning.py
│   ├── eda.py
│   ├── load_to_mysql.py
│   └── ...
│
├── sql/
│   └── queries.sql
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📊 Dashboard Preview

> Interactive Power BI Dashboard

![Dashboard](images/dashboard.png)

---

# 📈 Dataset Summary

| Metric | Value |
|--------|------:|
| Total Restaurants | 4,369 |
| Cities Covered | 3 |
| Average Rating | 3.98 |
| Highest Rating | 4.70 |
| Lowest Rating | 2.10 |

---

# ✨ Dashboard Features

- ⭐ Total Restaurants KPI
- ⭐ Average Rating KPI
- ⭐ Highest Rating KPI
- ⭐ Lowest Rating KPI
- 📍 Restaurant Count by City
- 📊 Average Rating by City
- 🏆 Top Rated Restaurants
- 🗺️ Interactive City Map
- 📋 Restaurant Details Table
- 🎯 Interactive Filters

---

# 💡 Skills Demonstrated

- Web Scraping
- Python Automation
- Data Cleaning
- Exploratory Data Analysis (EDA)
- SQL
- MySQL
- ETL Pipeline
- Dashboard Development
- Data Visualization
- Business Intelligence
- Git & GitHub

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/aamir-analyst/Zomato-Restaurant-Analytics.git
```

Navigate to the project

```bash
cd Zomato-Restaurant-Analytics
```

Install required packages

```bash
pip install -r requirements.txt
```

---

# ▶️ How to Run

### 1. Scrape Restaurant Links

```bash
python scripts/links_scraper.py
```

### 2. Scrape Restaurant Details

```bash
python scripts/details_scraper.py
```

### 3. Merge Batch Files

```bash
python scripts/merge_batches.py
```

### 4. Clean Dataset

```bash
python scripts/cleaning.py
```

### 5. Perform Exploratory Data Analysis

```bash
python scripts/eda.py
```

### 6. Load Data into MySQL

```bash
python scripts/load_to_mysql.py
```

### 7. Open Dashboard

Open the Power BI dashboard:

```text
dashboards/zomato_dashboard.pbix
```

---

# 📌 Key Insights

- Ghaziabad has the highest number of restaurants in the current dataset.
- Average restaurant rating is approximately **3.98**.
- Most restaurants have ratings between **3.5 and 4.5**.
- Power BI dashboard enables interactive city-wise restaurant analysis.
- KPIs help identify restaurant performance at a glance.

---

# 📈 Future Improvements

- Add more NCR cities
- Cuisine-wise analytics
- Cost for Two analysis
- Delivery Time analysis
- Scheduled automated scraping
- Deploy dashboard using Power BI Service
- Build a Streamlit web application

---

# 📷 Screenshots

| Dashboard |
|-----------|
| ![](images/dashboard.png) |

---

# 👨‍💻 Author

## Aamir

**B.Sc. Data Science & Artificial Intelligence**

📧 GitHub

https://github.com/aamir-analyst

💼 LinkedIn

https://www.linkedin.com/in/aamir-53635738b/

---

# 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

If you'd like to improve this project:

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Submit a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you found this project useful, please consider giving it a **⭐ Star** on GitHub.

It helps support the project and motivates future improvements.

---

**Made with ❤️ using Python, Selenium, MySQL & Power BI**