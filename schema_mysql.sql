CREATE DATABASE IF NOT EXISTS retail;
USE retail;

CREATE TABLE IF NOT EXISTS products(
    id INT PRIMARY KEY,
    name VARCHAR(50),
    category VARCHAR(50),
    price FLOAT,
    quantity INT
);

INSERT INTO products VALUES
(101, 'Apple', 'Fruits', 120, 50),
(102, 'Banana', 'Fruits', 60, 12),
(103, 'Basmati Rice 5kg', 'Grocery', 650, 25),
(104, 'Milk 1L', 'Dairy', 58, 40),
(105, 'Notebook A4', 'Stationery', 70, 30);
