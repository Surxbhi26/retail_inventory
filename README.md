# Retail Inventory Management System (Streamlit + DB-API)

Lab Exercise 10 – A Streamlit web app for CRUD operations on the `products`
table using SQLite (`retail.db`) and MySQL (`retail` database).

## Files
- `app.py` – Streamlit interface (Create, Read, Update, Delete)
- `db.py` – Database functions (DB-API, parameterized queries, commit/rollback)
- `retail.db` – SQLite database with sample data
- `schema_mysql.sql` – MySQL schema and sample data
- `requirements.txt` – Required packages

## Setup
```bash
pip install -r requirements.txt
```
For MySQL, run `schema_mysql.sql` in MySQL and set your password in
`MYSQL_CONFIG` inside `db.py`.

## Run
```bash
streamlit run app.py
```
Open http://localhost:8501 in the browser.
