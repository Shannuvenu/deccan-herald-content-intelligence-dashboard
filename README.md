# Deccan Herald Content Intelligence Dashboard

## Overview

This project was developed to understand the complete data analytics workflow using real-world data. Instead of working with a pre-built dataset, I collected live news content from the Deccan Herald website using Python web scraping techniques and transformed it into a structured dataset for analysis.

The project demonstrates how data can be collected, stored, analyzed, and visualized using industry-relevant tools such as Python, SQL Server, and Power BI.

---

## Objective

The main objective of this project is to analyze news content published on the Deccan Herald website and create a dashboard that provides insights into article distribution across different categories.

This project was built to gain practical experience in:

* Data Collection
* Data Cleaning
* Database Management
* SQL Querying
* Data Visualization
* Dashboard Development

---

## Technologies Used

* Python
* Requests
* BeautifulSoup
* Pandas
* SQL Server
* SQLAlchemy
* Power BI

---

## Project Workflow

### 1. Data Collection

News headlines and article links were collected from the Deccan Herald website using Python web scraping.

### 2. Data Processing

The scraped data was cleaned, structured, and stored in CSV format using Pandas.

### 3. Database Storage

The processed dataset was imported into SQL Server for storage and analysis.

### 4. Data Analysis

SQL queries were used to analyze article counts, category distribution, and content trends.

### 5. Dashboard Creation

Power BI was used to build an interactive dashboard that presents the collected insights visually.

---

## Dashboard Features

* Total Articles Collected
* Category-wise Article Distribution
* Interactive Category Filter
* Latest Headlines Table
* Content Analytics Dashboard

---

## Key Insights

* A total of 35 articles were collected and analyzed.
* News content was categorized into multiple sections including India, Business, Sports, Education, Entertainment, World, and Other.
* The India category contained the highest number of articles in the collected dataset.
* The dashboard allows quick exploration of content distribution across categories.

---

## Project Structure

```text
Deccan-Herald-Content-Intelligence/
│
├── dh_scraper.py
├── load_to_sql.py
├── dh_articles.csv
├── README.md
├── requirements.txt
│
└── screenshots/
    └── dashboard.png
```

## Future Improvements

* Collect larger datasets across multiple news categories
* Automate daily data collection
* Perform sentiment analysis on headlines
* Add keyword and trend analysis
* Deploy an interactive web dashboard using Streamlit

---

## Author

Venugopal K

BCA Student | Data Analytics & Digital Media

This project was developed as a practical learning exercise to apply Python, SQL Server, and Power BI skills on real-world news data.
