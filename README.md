# 🍫 Chocolate Sales Analytics Dashboard (2023–2024)

> End-to-end data analytics project on 1,000,000 chocolate retail transactions across 6 countries, 100 stores, and 200 products.

![Python](https://img.shields.io/badge/Python-3.11+-brown?style=flat-square&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-blue?style=flat-square&logo=pandas)
![Chart.js](https://img.shields.io/badge/Chart.js-4.4-orange?style=flat-square)
![Dataset](https://img.shields.io/badge/Dataset-Kaggle-20beff?style=flat-square&logo=kaggle)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 📌 Project Overview

This project performs a **complete business intelligence analysis** of a chocolate retail dataset using a star schema design. It covers sales trends, product performance, customer segmentation, store comparison, and revenue forecasting — all presented in a **fully interactive HTML dashboard** with no dependencies.

### 🔍 Key Findings

| Insight | Finding |
|---------|---------|
| **Top Category** | Praline — €6.67M (26.4% of revenue) |
| **Top Brand** | Ferrero — €4.69M |
| **Top Country** | Canada — €5.04M |
| **Best Channel** | Airport stores — €7.54M (29.9%) |
| **Top Product** | Dark Chocolate 50% — €1.78M, 209K units |
| **Profit Margin** | Consistent **40%** across all brands |
| **Top Age Group** | 56–70 — €7.21M (28.6% of revenue) |
| **YoY Growth** | +0.1% (stable, mature market) |

---

## 🚀 Quick Start

```bash
git clone https://github.com/Yassenye/chocolate-sales-analytics
cd chocolate-sales-analytics

# Install dependencies
pip install pandas

# Place the dataset CSVs in /data folder:
# data/sales.csv, products.csv, stores.csv, customers.csv, calendar.csv

# Run analysis
python analyze.py

# Open dashboard
# → Open dashboard.html in your browser
```

---

## 📁 Project Structure

```
chocolate-sales-analytics/
│
├── analyze.py          # Full analysis engine (Pandas)
├── dashboard.html      # Interactive dashboard (5 pages, 15+ charts)
├── requirements.txt
│
└── data/
    ├── sales.csv       # 1,000,000 transactions (fact table)
    ├── products.csv    # 200 chocolate products
    ├── stores.csv      # 100 retail stores
    ├── customers.csv   # 50,000 customers
    └── calendar.csv    # Date dimension table
```

---

## 📊 Dashboard Pages

| Page | Content |
|------|---------|
| **Overview** | KPI cards, monthly trend, category donut, country bars, discount analysis |
| **Products** | Top 15 table, brand comparison, category deep-dive, radar chart |
| **Stores & Geography** | Country table, store type polar, weekday patterns |
| **Customers** | Age group bars, gender split, loyalty analysis, segment table |
| **Trends & Forecast** | Full timeline, YoY comparison, MoM growth, 3-month forecast |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| **Python + Pandas** | Data loading, merging, aggregation |
| **Chart.js 4.4** | 15+ interactive chart types |
| **Star Schema** | Fact + 4 dimension tables |
| **Vanilla JS** | No framework, pure performance |

---

## 📈 Analysis Performed

- ✅ Revenue & profit trend analysis (monthly, annual)
- ✅ Product category & brand performance
- ✅ Geographic market comparison (6 countries)
- ✅ Store channel analysis (Airport, Mall, Online, Retail)
- ✅ Customer segmentation (age, gender, loyalty)
- ✅ Discount tier impact analysis
- ✅ Day-of-week revenue patterns
- ✅ Year-over-year growth comparison
- ✅ 3-month seasonal revenue forecast

---

## 📄 Dataset

**Source**: [Chocolate Sales Dataset — Kaggle](https://www.kaggle.com/)  
**Size**: 1,000,000 transactions | 2023–2024 | Synthetic retail data  
**Schema**: Star schema (1 fact table + 4 dimension tables)

---

## 📄 License

MIT — free to use and adapt for educational and portfolio purposes.
