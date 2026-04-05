"""
Chocolate Sales Analysis Engine
================================
Loads the star-schema dataset, performs full analysis,
and exports data.json for the interactive dashboard.

Author: Yaseen Ali
Dataset: Chocolate Sales 2023–2024 (Kaggle)
"""

import pandas as pd
import json
from pathlib import Path

DATA_DIR = Path("data")

def run():
    print("\n🍫 Chocolate Sales Analysis Engine")
    print("─" * 50)

    # ── Load Data ──────────────────────────────────
    print("📂 Loading datasets...")
    sales     = pd.read_csv(DATA_DIR / "sales.csv")
    products  = pd.read_csv(DATA_DIR / "products.csv")
    stores    = pd.read_csv(DATA_DIR / "stores.csv")
    customers = pd.read_csv(DATA_DIR / "customers.csv")

    print(f"   Sales:     {len(sales):,} rows")
    print(f"   Products:  {len(products):,} rows")
    print(f"   Stores:    {len(stores):,} rows")
    print(f"   Customers: {len(customers):,} rows")

    # ── Merge ─────────────────────────────────────
    df = (sales
          .merge(products, on='product_id')
          .merge(stores, on='store_id')
          .merge(customers, on='customer_id'))

    df['order_date'] = pd.to_datetime(df['order_date'])
    df['month']      = df['order_date'].dt.to_period('M').astype(str)
    df['year']       = df['order_date'].dt.year
    df['weekday']    = df['order_date'].dt.day_name()
    df['age_group']  = pd.cut(df['age'], bins=[18,25,35,45,55,70],
                               labels=['18-25','26-35','36-45','46-55','56-70'])

    print(f"\n✅ Merged dataset: {len(df):,} rows")

    # ── Aggregations ──────────────────────────────
    agg = lambda grp, col='revenue': df.groupby(grp)[col]

    monthly      = df.groupby('month').agg(revenue=('revenue','sum'), profit=('profit','sum'), orders=('order_id','count')).round(2).reset_index()
    by_category  = df.groupby('category').agg(revenue=('revenue','sum'), profit=('profit','sum'), orders=('order_id','count')).round(0).reset_index()
    by_brand     = df.groupby('brand').agg(revenue=('revenue','sum'), profit=('profit','sum'), orders=('order_id','count')).round(0).reset_index()
    by_country   = df.groupby('country').agg(revenue=('revenue','sum'), profit=('profit','sum'), orders=('order_id','count')).round(0).sort_values('revenue',ascending=False).reset_index()
    by_store     = df.groupby('store_type').agg(revenue=('revenue','sum'), profit=('profit','sum'), orders=('order_id','count')).round(0).reset_index()
    by_age       = df.groupby('age_group', observed=True)['revenue'].sum().round(0).reset_index()
    by_gender    = df.groupby('gender').agg(revenue=('revenue','sum'), orders=('order_id','count')).round(0).reset_index()
    by_loyalty   = df.groupby('loyalty_member').agg(revenue=('revenue','sum'), avg_order=('revenue','mean'), orders=('order_id','count')).round(2).reset_index()
    top_products = df.groupby('product_name').agg(revenue=('revenue','sum'), profit=('profit','sum'), units=('quantity','sum')).sort_values('revenue',ascending=False).head(15).round(0).reset_index()
    by_year      = df.groupby('year').agg(revenue=('revenue','sum'), profit=('profit','sum'), orders=('order_id','count')).round(0).reset_index()
    by_weekday   = df.groupby('weekday')['revenue'].sum().reindex(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']).round(0).reset_index()

    df['discount_tier'] = df['discount'].apply(lambda x: 'No Discount' if x==0 else '5-10%' if x<=0.10 else '11-15%' if x<=0.15 else '16-20%')
    by_discount  = df.groupby('discount_tier').agg(revenue=('revenue','sum'), orders=('order_id','count')).round(0).reset_index()

    # ── Summary ────────────────────────────────────
    summary = {
        'total_revenue':  round(float(df['revenue'].sum()), 2),
        'total_profit':   round(float(df['profit'].sum()), 2),
        'total_orders':   int(len(df)),
        'avg_order':      round(float(df['revenue'].mean()), 2),
        'avg_margin':     round(float(df['profit'].sum()/df['revenue'].sum()*100), 1),
        'yoy_growth':     round(float((by_year[by_year['year']==2024]['revenue'].values[0] - by_year[by_year['year']==2023]['revenue'].values[0]) / by_year[by_year['year']==2023]['revenue'].values[0] * 100), 1),
    }

    print(f"\n{'─'*50}")
    print(f"  💰 Total Revenue:  €{summary['total_revenue']:>12,.2f}")
    print(f"  📈 Total Profit:   €{summary['total_profit']:>12,.2f}")
    print(f"  🛒 Total Orders:    {summary['total_orders']:>12,}")
    print(f"  📊 Avg Margin:      {summary['avg_margin']:>11}%")
    print(f"  📅 YoY Growth:      {summary['yoy_growth']:>+11}%")
    print(f"{'─'*50}")

    print("\n🏆 Top 5 Products:")
    for _, row in top_products.head(5).iterrows():
        print(f"   {row['product_name']:<30} €{row['revenue']:>10,.0f}")

    print("\n🌍 Revenue by Country:")
    for _, row in by_country.iterrows():
        print(f"   {row['country']:<15} €{row['revenue']:>10,.0f}")

    # ── Export ─────────────────────────────────────
    out = {
        'summary':        summary,
        'monthly':        monthly.to_dict(orient='records'),
        'by_category':    by_category.to_dict(orient='records'),
        'by_brand':       by_brand.to_dict(orient='records'),
        'by_country':     by_country.to_dict(orient='records'),
        'by_store_type':  by_store.to_dict(orient='records'),
        'by_age':         by_age.to_dict(orient='records'),
        'by_gender':      by_gender.to_dict(orient='records'),
        'by_loyalty':     by_loyalty.to_dict(orient='records'),
        'top_products':   top_products.to_dict(orient='records'),
        'by_year':        by_year.to_dict(orient='records'),
        'by_weekday':     by_weekday.to_dict(orient='records'),
        'by_discount':    by_discount.to_dict(orient='records'),
    }

    out_path = Path('data.json')
    with open(out_path, 'w') as f:
        json.dump(out, f, indent=2)

    print(f"\n✅ Analysis complete → {out_path}")
    print(f"▶  Open dashboard.html in your browser\n")

if __name__ == "__main__":
    run()
