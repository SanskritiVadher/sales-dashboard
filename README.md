# Sales Dashboard

An interactive Streamlit dashboard for exploring sales revenue, profit, and performance
across regions, categories, and products.

## Features

- **Revenue KPI** and **Profit KPI** (with margin %)
- **Sales by Region** (bar chart)
- **Sales by Category** (donut chart)
- **Monthly Trend** (revenue & profit line chart)
- **Top Products** (horizontal bar chart, adjustable count)
- **Interactive filters**: date range, region, category, product
- Upload your own CSV or use auto-generated sample data
- Download filtered data as CSV

## Project Structure

```
sales_dashboard/
├── app.py                 # Main Streamlit app
├── requirements.txt       # Python dependencies
├── utils/
│   ├── __init__.py
│   ├── data.py             # Sample data generation / CSV loading
│   └── metrics.py          # KPI and aggregation logic
└── README.md
```

## Setup (VS Code / Local)

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate      # macOS/Linux
   venv\Scripts\activate         # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   streamlit run app.py
   ```

4. Open the URL shown in the terminal (usually `http://localhost:8501`).

## Using Your Own Data

Upload a CSV via the sidebar with these columns:

| Column   | Type   | Description             |
|----------|--------|--------------------------|
| Date     | date   | Transaction date         |
| Region   | text   | Sales region             |
| Category | text   | Product category         |
| Product  | text   | Product name             |
| Units    | number | Units sold                |
| Revenue  | number | Revenue for the row       |
| Cost     | number | Cost for the row          |
| Profit   | number | Revenue minus Cost        |

If no file is uploaded, the app generates realistic sample data automatically.

## Notes

- Built with `streamlit`, `pandas`, `numpy`, and `plotly`.
- All charts are interactive (zoom, hover, pan) via Plotly.
- Filters update all KPIs and charts in real time.
