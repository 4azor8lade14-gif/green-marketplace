# 🌱 Green Marketplace – A Green E-Commerce Solution

**Green Marketplace** is a modern, carbon-efficient e-commerce platform built with **Flask** and **SQLAlchemy**.  
This project is a commitment to a greener digital footprint, emphasizing sustainability in both its operations and its code.

---

## ✨ Features

- **Carbon-Efficient Operations**  
  Backend code is optimized for database queries to reduce processing time and energy consumption.  
  Functions like `get_cart_items()` and `get_cart_total()` are designed to lower computational costs, contributing to a reduced carbon footprint.

- **User Authentication**  
  Secure registration and login with password hashing via `werkzeug.security`.

- **Shopping Cart & Order Management**  
  Full-featured shopping cart system with order placement and viewing.

- **Product Catalog**  
  Paginated product listings with individual product detail pages.

- **Persistent Data**  
  Data stored in a **SQLite** database using SQLAlchemy ORM for products, users, and orders.

---

## 🌍 A Note on Green Computing
As the sole developer, I believe that sustainable software development is a key part of fighting climate change.
By writing efficient code that uses fewer computational resources, we are directly reducing energy consumption and carbon emissions.

This project includes optimizations like:

Single, well-structured database queries in `get_cart_items()` and `get_cart_total()`.

Avoiding inefficient multiple queries inside loops.





