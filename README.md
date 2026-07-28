
# Client Query Management System

## 📌 Project Overview

The **Client Query Management System** is a Streamlit-based web application developed to simplify the process of managing client queries. It enables clients to submit their queries through an interactive interface, while support staff can view and manage those queries efficiently using a dashboard.

The project uses **Python** for application logic, **Streamlit** for the web interface, **MySQL** for persistent data storage, and **Pandas** for data preprocessing and handling. The dataset was cleaned and analyzed using **Google Colab** before being integrated into the application.

---

## 🎯 Problem Statement

Organizations often struggle to manage customer queries manually, resulting in delayed responses and poor tracking. This project provides a centralized platform to collect, store, and manage client queries efficiently.

---

## 🚀 Features

* User-friendly login interface
* Client query submission
* Support dashboard to view submitted queries
* MySQL database integration for permanent storage
* Data preprocessing using Pandas
* Cleaned dataset generated through Exploratory Data Analysis (EDA)
* Simple and interactive Streamlit web interface

---

## 🛠️ Technologies Used

| Technology   | Purpose                             |
| ------------ | ----------------------------------- |
| Python       | Backend logic                       |
| Streamlit    | Web application framework           |
| MySQL        | Database management                 |
| Pandas       | Data preprocessing and manipulation |
| Google Colab | Exploratory Data Analysis (EDA)     |
| Git & GitHub | Version control                     |

---

## 📂 Project Structure

```text
Client-Query-Management-System/
│
├── app.py
├── db_connection.py
├── create_tables.py
├── load_data.py
├── requirements.txt
├── README.md
├── cleaned_queries.csv
├── screenshots/
└── model/
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/Client-Query-Management-System.git
cd Client-Query-Management-System
```

### Create a virtual environment (Optional)

```bash
python -m venv venv
```

### Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🗄️ Database Setup

1. Install MySQL Server.
2. Create a database.

```sql
CREATE DATABASE client_query_db;
```

3. Update your MySQL username and password in `db_connection.py`.

4. Create the required tables.

```bash
python create_tables.py
```

5. Load the cleaned dataset.

```bash
python load_data.py
```

---

## ▶️ Running the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📊 Data Preprocessing

The dataset was preprocessed using **Google Colab** before being integrated into the application.

The preprocessing included:

* Removing duplicate records
* Handling missing values
* Checking data types
* Exploratory Data Analysis (EDA)
* Exporting the cleaned dataset as `cleaned_queries.csv`

---

## 📸 Screenshots

Add your project screenshots inside the `screenshots` folder and reference them below.

### Login Page

```text
screenshots/login.png
```

### Client Query Page

```text
screenshots/client_page.png
```

### Support Dashboard

```text
screenshots/support_dashboard.png
```

---

## 📈 Future Enhancements

* Email notifications for query updates
* User authentication using encrypted passwords
* Query priority management
* Search and filtering options
* Analytics dashboard
* Deployment on cloud platforms

---

## 📚 Skills Demonstrated

* Python Programming
* Database Connectivity
* SQL
* Streamlit Application Development
* Data Cleaning
* Exploratory Data Analysis
* Pandas
* Git & GitHub
* Problem Solving

---

## 👩‍💻 Author

**Palanki Naga Charishma**

Bachelor of Technology (Computer Science and Engineering)

Koneru Lakshmaiah University

---

## 📄 License

This project is developed for educational and learning purposes.
