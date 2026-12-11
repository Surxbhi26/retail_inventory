# db.py - Database functions using Python DB-API (sqlite3 / mysql.connector)
import sqlite3
import mysql.connector

# Change these to your MySQL details
MYSQL_CONFIG = {"host": "localhost", "user": "root", "password": "sur@2005"}


def connect_db(choice):
    """Return connection and cursor for SQLite or MySQL."""
    if choice == "SQLite":
        con = sqlite3.connect("retail.db")
    else:
        con = mysql.connector.connect(**MYSQL_CONFIG)
        cur = con.cursor()
        cur.execute("CREATE DATABASE IF NOT EXISTS retail")
        cur.execute("USE retail")
        cur.close()
    return con, con.cursor()


def ph(choice):
    """Placeholder: ? for SQLite, %s for MySQL."""
    return "?" if choice == "SQLite" else "%s"


def run_query(choice, query, params=(), fetch=False):
    """Execute a parameterized query with commit/rollback and close."""
    con = cur = None
    try:
        con, cur = connect_db(choice)
        cur.execute(query, params)
        result = cur.fetchall() if fetch else cur.rowcount
        con.commit()
        return result
    except Exception as e:
        if con:
            con.rollback()
        raise e
    finally:
        if cur:
            cur.close()
        if con:
            con.close()


def create_table(choice):
    if choice == "SQLite":
        q = """CREATE TABLE IF NOT EXISTS products(
               id INTEGER PRIMARY KEY, name TEXT, category TEXT,
               price REAL, quantity INTEGER)"""
    else:
        q = """CREATE TABLE IF NOT EXISTS products(
               id INT PRIMARY KEY, name VARCHAR(50), category VARCHAR(50),
               price FLOAT, quantity INT)"""
    run_query(choice, q)


def insert(choice, pid, name, category, price, quantity):
    p = ph(choice)
    q = f"INSERT INTO products VALUES({p},{p},{p},{p},{p})"
    return run_query(choice, q, (pid, name, category, price, quantity))


def display(choice):
    return run_query(choice, "SELECT * FROM products", fetch=True)


def search(choice, category):
    p = ph(choice)
    q = f"SELECT * FROM products WHERE category = {p}"
    return run_query(choice, q, (category,), fetch=True)


def get_by_id(choice, pid):
    p = ph(choice)
    rows = run_query(choice, f"SELECT * FROM products WHERE id = {p}", (pid,), fetch=True)
    return rows[0] if rows else None


def update(choice, pid, name, category, price, quantity):
    p = ph(choice)
    q = f"UPDATE products SET name={p}, category={p}, price={p}, quantity={p} WHERE id={p}"
    return run_query(choice, q, (name, category, price, quantity, pid))


def delete(choice, pid):
    p = ph(choice)
    return run_query(choice, f"DELETE FROM products WHERE id = {p}", (pid,))
