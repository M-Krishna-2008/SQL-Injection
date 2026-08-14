# SQL Injection — Vulnerable vs Secure Flask Application

A hands-on cybersecurity project demonstrating **SQL Injection** in a Flask application and how the vulnerability can be mitigated using **SQLAlchemy ORM**.

## 📌 Project Overview

This project contains two versions of the same application:

* **`vulnerable/`** — demonstrates an application vulnerable to SQL Injection through unsafe SQL query construction.
* **`secure/`** — demonstrates a safer implementation using SQLAlchemy ORM.

The goal of the project is to understand how SQL Injection occurs and how secure database interaction can prevent it.

## 📂 Project Structure

```text
SQL-Injection/
│
├── vulnerable/
│   ├── app.py
│   ├── database.db
│   ├── templates/
│   └── ...
│
├── secure/
│   ├── app.py
│   ├── models.py
│   ├── templates/
│   └── ...
```

## 🔴 Vulnerable Version

The `vulnerable` directory contains a Flask application that uses unsafe SQL query construction.

When user-controlled input is directly incorporated into an SQL query, an attacker may be able to manipulate the query's intended logic.

### Vulnerability

```text
User Input
     ↓
Unsafe SQL Query Construction
     ↓
SQLite Database
     ↓
SQL Injection
```

This version is intentionally vulnerable for educational and security-testing purposes.

## 🟢 Secure Version

The `secure` directory contains an improved implementation using **SQLAlchemy ORM**.

SQLAlchemy provides an abstraction layer for interacting with the database and helps prevent unsafe construction of SQL queries from user input.

### Secure Approach

```text
User Input
     ↓
SQLAlchemy ORM
     ↓
Parameterized Database Interaction
     ↓
SQLite Database
     ↓
SQL Injection Mitigated
```

## ⚔️ Vulnerable vs Secure

| Aspect               | Vulnerable                | Secure                     |
| -------------------- | ------------------------- | -------------------------- |
| Database             | SQLite                    | SQLite                     |
| Framework            | Flask                     | Flask                      |
| Database Interaction | Raw SQL                   | SQLAlchemy ORM             |
| User Input           | Unsafe query construction | Safer database interaction |
| SQL Injection        | Vulnerable                | Mitigated                  |

## 🛠️ Technologies Used

* Python
* Flask
* SQLite
* SQLAlchemy
* HTML
* Jinja2

## 🎯 Learning Objectives

Through this project, I explored:

* How SQL Injection vulnerabilities occur
* How unsafe SQL queries can be manipulated
* The security risks of directly using user input in SQL queries
* How SQLAlchemy ORM can provide safer database interaction
* The importance of secure database query practices

## ⚠️ Disclaimer

This project was created **for educational and cybersecurity learning purposes**.

The vulnerable application is intentionally insecure and should only be run in a controlled local environment. Do not deploy the vulnerable version to a publicly accessible server.

## 👨‍💻 Author

**Krishna**

Cybersecurity Student | Security Enthusiast
