# SQL Injection Vulnerability Scanner & Lab

This project is a educational laboratory environment designed to demonstrate how **SQL Injection (SQLi)** vulnerabilities work in web applications and how they can be automatically detected.

## 🚀 Project Components

The project consists of two main parts:

1.  **`sqli_tool.py` (The Scanner):** A Python script that crawls a target login page, identifies input fields, and automatically tests various SQL injection payloads to attempt a login bypass.
2.  **`vulnerable_app.py` (The Target):** A Flask-based web server that is intentionally coded with a SQL injection vulnerability. It uses an in-memory SQLite database to simulate a real-world insecure login system.

## 🛠️ Requirements

Ensure you have Python installed, then install the necessary libraries:

```bash
pip install requests beautifulsoup4 flask
```

## 📖 How to Use

To test the scanner in a safe, local environment, follow these steps:

### Step 1: Start the Vulnerable Server
Open a terminal and run the target application:
```bash
python vulnerable_app.py
```
The server will start at `http://127.0.0.1:5000`.

### Step 2: Run the Vulnerability Scanner
Open a **new** terminal and run the scanner against the local server:
```bash
python sqli_tool.py http://127.0.0.1:5000/
```

### Step 3: Analyze the Results
*   The **Scanner Terminal** will show which payloads successfully bypassed the login.
*   The **Server Terminal** will print the raw SQL queries being executed, allowing you to see how the payload manipulates the database logic.

## 🧪 Common Payloads Used
*   `' OR '1'='1` - Logic-based bypass.
*   `admin'--` - Comment-based bypass (ignores password check).
*   `" OR "1"="1` - Double-quote variation.

## ⚠️ Disclaimer

**FOR EDUCATIONAL PURPOSES ONLY.**
This tool and laboratory are created for learning and authorized security testing. Never use this tool against websites or systems you do not own or have explicit, written permission to test. Unauthorized access to computer systems is illegal.
