# 🍽️ Zomato Restaurant Analytics Dashboard

An end-to-end **Data Analytics Project** that collects restaurant data from **Zomato** using **Selenium**, processes it with **Python & Pandas**, stores it in **MySQL**, and visualizes business insights using an **interactive Power BI Dashboard**.

---

## 📌 Project Overview

This project demonstrates a complete Data Analytics pipeline, from web scraping to dashboard visualization.

### Workflow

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
|-----------|------------|
| Programming Language | Python |
| Web Scraping | Selenium |
| Data Processing | Pandas, NumPy |
| Database | MySQL |
| Data Visualization | Power BI |
| Version Control | Git & GitHub |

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
│   ├── dashboard.png
│   └── zomato_page.png
│
├── logs/
├── notebooks/
│
├── scripts/
│   ├── links_scraper.py
│   ├── details_scraper.py
│   ├── merge_batches.py
│   ├── cleaning.py
│   ├── eda.py
│   ├── load_to_mysql.py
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
|---------|------:|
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

- Python Programming
- Selenium Web Scraping
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Pandas & NumPy
- SQL & MySQL
- ETL Pipeline
- Power BI Dashboard Development
- Data Visualization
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

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Project

### 1️⃣ Scrape Restaurant Links

```bash
python scripts/links_scraper.py
```

### 2️⃣ Scrape Restaurant Details

```bash
python scripts/details_scraper.py
```

### 3️⃣ Merge Batch Files

```bash
python scripts/merge_batches.py
```

### 4️⃣ Clean Dataset

```bash
python scripts/cleaning.py
```

### 5️⃣ Perform EDA

```bash
python scripts/eda.py
```

### 6️⃣ Load Data into MySQL

```bash
python scripts/load_to_mysql.py
```

### 7️⃣ Open Power BI Dashboard

```
dashboards/zomato_dashboard.pbix
```

---

# 📌 Key Insights

- Ghaziabad has the highest number of restaurants in the dataset.
- Average restaurant rating is approximately **3.98**.
- Most restaurants have ratings between **3.5 and 4.5**.
- Interactive Power BI dashboard enables city-wise restaurant analysis.
- KPIs provide quick business insights.

---

# 📷 Additional Screenshots

## Dashboard

![Dashboard](images/dashboard.png)

## Zomato Scraping Page

![Zomato Scraping](images/zomato_page.png)

---

# 🔮 Future Improvements

- Add more NCR cities
- Cuisine-wise Analytics
- Cost for Two Analysis
- Delivery Time Analysis
- Automated Daily Scraping
- Power BI Service Deployment
- Streamlit Web Application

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

Contributions are welcome!

1. Fork this repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

# 📄 License

This project is licensed under the **MIT License**.

---

# ⭐ Support

If you found this project helpful, consider giving it a **⭐ Star** on GitHub.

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