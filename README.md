# 🍽️ Zomato Restaurant Analytics Dashboard

An End-to-End **Data Analytics Project** that collects restaurant data from **Zomato** using Selenium, cleans and transforms it with **Python & Pandas**, stores it in **MySQL**, and visualizes business insights using an **interactive Power BI Dashboard**.

---

## 📌 Project Overview

This project demonstrates the complete Data Analytics workflow, from web scraping to interactive business intelligence dashboards.

### 🔄 Workflow

```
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
Raw CSV Dataset
      │
      ▼
Data Cleaning (Pandas)
      │
      ▼
Exploratory Data Analysis (EDA)
      │
      ▼
MySQL Database
      │
      ▼
Power BI Dashboard
```

---

# 🚀 Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Web Scraping | Selenium |
| Data Processing | Pandas, NumPy |
| Database | MySQL |
| Data Visualization | Power BI |
| Version Control | Git & GitHub |

---

# 📂 Project Structure

```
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
│   ├── dashboard.png
│   ├── zomato_page.png
│   └── ...
│
├── logs/
│
├── notebooks/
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

> Power BI Dashboard

![Dashboard](images/dashboard.png)

---

# 📈 Dataset Summary

| Metric | Value |
|--------|-------:|
| Total Restaurants | 4,369 |
| Cities Covered | 3 |
| Average Rating | 3.98 |
| Highest Rating | 4.70 |
| Lowest Rating | 2.10 |

---

# ✨ Dashboard Features

- 📊 Total Restaurants KPI
- ⭐ Average Rating KPI
- 📈 Highest Rating KPI
- 📉 Lowest Rating KPI
- 🏙️ Restaurant Count by City
- ⭐ Average Rating by City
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
- Data Visualization
- Business Intelligence
- Power BI Dashboard Development
- Git & GitHub

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/aamir-analyst/Zomato-Restaurant-Analytics.git
```

Move into the project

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

### 7. Open Power BI Dashboard

```
dashboards/zomato.pbix
```

---

# 📌 Key Insights

- Ghaziabad contains the highest number of restaurants in the dataset.
- The average restaurant rating is approximately **3.98**.
- Most restaurants have ratings between **3.5 and 4.5**.
- The dashboard enables interactive city-wise restaurant analysis.
- KPIs provide a quick overview of restaurant performance.

---

# 🔮 Future Improvements

- Add more NCR cities
- Cuisine-wise analytics
- Cost for Two analysis
- Delivery Time analysis
- Automated scheduled scraping
- Deploy dashboard to Power BI Service
- Build a Streamlit web application

---

# 📷 Additional Screenshots

### Zomato Scraping Page

![Zomato](images/zomato_page.png)

---

# 👨‍💻 Author

## Aamir

**B.Sc. Data Science & Artificial Intelligence**

### GitHub

https://github.com/aamir-analyst

### LinkedIn

https://www.linkedin.com/in/aamir-53635738b/

---

# 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

To contribute:

1. Fork this repository.
2. Create a new branch.
3. Commit your changes.
4. Push the branch.
5. Create a Pull Request.

---

# 📄 License

This project is licensed under the **MIT License**.

---

# ⭐ Support

If you found this project useful, please consider giving it a **Star ⭐** on GitHub.

It helps support the project and motivates future improvements.

---

## 🚀 Built With

- Python
- Selenium
- Pandas
- NumPy
- MySQL
- Power BI
- Git
- GitHub

---

**Made with ❤️ by Aamir**