# AI Business Intelligence Platform for SMEs

An **AI-powered Business Intelligence (BI) platform** designed to help Small and Medium Enterprises (SMEs) upload their data, automatically generate insights, visualize KPIs, detect anomalies, and predict future performance.

The platform democratizes advanced analytics by providing an **intuitive web-based interface** that enables non-technical business owners to leverage **machine learning, forecasting, and automated data analysis**.

---

# Project Overview

Many SMEs struggle to extract insights from their business data due to lack of technical expertise or expensive enterprise BI tools.

This platform provides:

* Automated data exploration
* AI-driven insights
* KPI dashboards tailored for industry sectors
* Predictive analytics
* Anomaly detection
* Forecasting models
* Downloadable reports

The system is built using a **modular architecture** and deployed using containers to ensure **scalability, reliability, and security**.

---

# Key Features

## 1. User Authentication & Security

* Secure user registration and login
* Password hashing using Argon2
* Role-Based Access Control (RBAC)
* User-specific data isolation
* Activity logging for audit trails

## 2. File Upload & Data Ingestion

* Upload CSV or Excel datasets
* Automatic validation and encoding checks
* Dataset preview before processing
* Secure storage of uploaded datasets
* Metadata logging in the database

Supported formats:

* `.csv`
* `.xlsx`

---

## 3. Automated Data Exploration (Auto-EDA)

The system automatically analyzes uploaded datasets and generates:

* Summary statistics
* Data distribution visualizations
* Correlation analysis
* Data type detection
* Interactive charts

Charts generated include:

* Histogram
* Bar chart
* Line chart
* Scatter plot
* Box plot
* Correlation heatmap

All charts are interactive and built with Plotly.

---

## 4. Dynamic KPI Engine

Users can select their industry, and the system calculates relevant KPIs automatically.

Supported industries:

* Retail
* Manufacturing
* Services

Example KPIs:

Retail:

* Total Sales
* Average Sales
* Sales Growth Rate
* Stock Turnover

Manufacturing:

* Production Volume
* Defect Rate
* Capacity Utilization

Services:

* Revenue Growth
* Customer Acquisition Rate
* Service Efficiency

All monetary metrics are displayed in **Nigerian Naira (₦)**.

---

## 5. Predictive Analytics

The system provides automated machine learning workflows.

Users can:

* Select a target variable
* Train multiple models
* Compare model performance

Models available:

* Linear Regression
* Random Forest
* XGBoost

Evaluation metrics include:

* MAE
* RMSE
* R² Score
* F1 Score (for classification)

---

## 6. Anomaly Detection

The platform automatically identifies unusual patterns or outliers in datasets.

Methods used:

* Isolation Forest
* Statistical outlier detection

Detected anomalies are highlighted and displayed for further investigation.

---

## 7. Forecasting Engine

Time-series forecasting allows businesses to predict future trends.

The forecasting module uses:

* Prophet model

Capabilities include:

* Sales forecasting
* Revenue forecasting
* Demand prediction
* Trend analysis

Forecasts include confidence intervals and visualization of predicted values.

---

## 8. Reporting & Export

Users can generate professional reports summarizing their analysis.

Reports include:

* Dataset summary
* Visualizations
* KPI dashboard
* Prediction results
* Forecast insights

Reports are generated using HTML templates and exported as:

* PDF

Reports are stored in the user’s secure folder.

---

# Project Architecture

```
ai_bi_platform/

app.py
config.py
database.py
auth.py

modules/
    eda_engine.py
    anomaly_detection.py
    forecasting.py
    kpi_engine.py
    prediction_engine.py
    report_generator.py
    chart_engine.py
    file_manager.py

pages/
    1_upload_data.py
    2_data_explorer.py
    3_kpi_dashboard.py
    4_predictions.py
    5_anomaly_detection.py
    6_forecasting.py
    7_reports.py
    8_admin_dashboard.py

utils/
    logger.py
    helpers.py
    security.py

templates/
    report_template.html

users/

Dockerfile
docker-compose.yml
requirements.txt
README.md
```

---

# Technology Stack

Frontend / Application

* Streamlit

Data Processing

* Pandas
* NumPy

Visualization

* Plotly

Machine Learning

* Scikit-learn
* XGBoost

Forecasting

* Prophet

Database

* MySQL

Authentication

* Argon2

Reporting

* Jinja2
* WeasyPrint

Deployment

* Docker
* Docker Compose

---

# Installation Guide

## 1. Clone the Repository

```bash
git clone https://github.com/julius-duru/ai-bi-platform.git
cd ai-bi-platform
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Configure Environment Variables

Create a `.env` file:

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=password
DB_NAME=ai_bi_tool
```

---

## 4. Run Application

```bash
streamlit run app.py
```

---

# Running with Docker

## Build Containers

```bash
docker-compose build
```

## Start Application

```bash
docker-compose up
```

The platform will be accessible at:

```
http://localhost:8501
```

---

# Database Schema

### Users Table

| Field    | Type    |
| -------- | ------- |
| id       | INT     |
| email    | VARCHAR |
| password | TEXT    |
| role     | VARCHAR |

### Activity Logs

| Field     | Type      |
| --------- | --------- |
| id        | INT       |
| user_id   | INT       |
| action    | VARCHAR   |
| timestamp | TIMESTAMP |

### File Metadata

| Field     | Type      |
| --------- | --------- |
| id        | INT       |
| user_id   | INT       |
| filename  | VARCHAR   |
| path      | TEXT      |
| timestamp | TIMESTAMP |

---

# Security Features

The platform implements several security best practices:

* Password hashing using Argon2
* Role-based access control
* Data isolation per user
* Secure database credentials via environment variables
* Activity logging
* Input validation for uploaded files

---

# Folder Isolation for Users

Each user receives a dedicated storage directory:

```
users/

  101/
      uploads/
      reports/

  102/
      uploads/
      reports/
```

This ensures data separation and security.

---

# Development Roadmap

Planned enhancements:

* AI-generated business insights
* Automated chart interpretation
* Natural language query interface
* Real-time data ingestion
* Stripe subscription payments
* Multi-user team collaboration
* Data warehouse integration

---

# Deployment Options

The platform can be deployed on:

* AWS EC2
* DigitalOcean
* Azure VM
* Google Cloud

Recommended deployment architecture:

```
Internet
   |
Load Balancer
   |
Docker Container
   |
MySQL Database
```

---

# Target Users

* Small and Medium Enterprises
* Business Analysts
* Data Analysts
* Startup founders
* Financial planners

Industries supported:

* Retail
* Manufacturing
* Service businesses

---

# Contribution Guidelines

Contributions are welcome.

Steps:

1. Fork the repository
2. Create a feature branch
3. Submit a pull request

---

# License

MIT License

---

# Author

Project developed as an **AI-powered analytics platform for SMEs** to simplify data-driven decision making and provide affordable business intelligence tools.

---

# Acknowledgements

Libraries used in this project:

* Pandas
* Scikit-learn
* Plotly
* Prophet
* Streamlit

---

# Screenshots (Optional)

You can include screenshots of:

* Dashboard
* KPI page
* Forecast charts
* Prediction comparison table

---

# Final Note

This platform demonstrates how **AI, machine learning, and data visualization** can be combined into a scalable analytics solution accessible to SMEs without requiring deep technical expertise.
