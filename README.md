# 📊 Streamlit Incident & Ticket Dashboard

This project is a multi-page Streamlit web application featuring:

- 🔐 **User Authentication** (Login/Register)
- 🗄️ **SQLite Backend Database**
- 📈 **Interactive Dashboards**
- 📁 **Multiple Dataset Visualization**
- 🛠️ **Clean, modular backend architecture**

It loads and visualizes 3 datasets:

- `cyber_incidents.csv`
- `it_tickets.csv`
- `datasets_metadata.csv`

All datasets are displayed with tables, expanders, and auto-generated charts.

---

## 🚀 Features

### 🔐 **Authentication System**
- Register new users  
- Log in using stored credentials  
- SQLite database (`intelligence.db`)  
- Backend located in `/app_backend`  

### 📊 **Dashboard Pages**
- Dynamic data loading from CSV files  
- Auto-detection of numeric columns  
- Interactive charts (line charts, bar charts, etc.)  
- Expanders for full dataset view .