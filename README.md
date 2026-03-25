# Python ETL Pipeline: Data Processing Mastery 🚀

This repository contains my final project for the **Data Processing** course. The goal of this project is to build a robust and automated ETL (Extract, Transform, Load) pipeline using Python to generate high-quality datasets for data-driven projects.

## Project Overview
The project implements a complete data processing workflow, following software engineering best practices. It covers everything from gathering raw data to cleaning and storing it in a structured format, ready for analysis or machine learning.

**Key Features:**
* **Software Engineering with Python:** Clean code practices and modular structure.
* **Data Repository Management:** Handling different data formats and storage types.
* **ETL Pipeline:** * **Extract:** Fetching relevant data from sources.
    * **Transform:** Data cleaning, handling missing values, and type conversion.
    * **Load:** Saving the processed data into a destination repository.
* **Automation:** Streamlining the pipeline for recurring data updates.

## Tech Stack
* **Language:** Python 3.x
* **Libraries:** Pandas, Requests, python-crontab, SQLAlchemy, beautifulsoup4, google-auth, google-api-python-client, pytest-cov
* **Tools:** Git, GitHub, Google Cloud Platform (Google Sheets API)

## Repository Structure
```text
├── data/                   # Raw and processed datasets (Ignored by Git)
├── scripts/                # Python modules for Extract, Transform, and Load
├── google-sheets-api.json  # API Credentials (Local only - NOT IN REPO)
├── main.py                 # Main entry point to run the pipeline
├── requirements.txt        # Project dependencies
└── .gitignore              # Files to be ignored by Git
```

## Getting Started
1. Prerequisites
Ensure you have Python installed. You can install the dependencies using:
```bash
pip install -r requirements.txt
```
2. Setup Credentials
Since this project uses Google Sheets API/Google Cloud, you need to place your google-sheets-api.json in the root directory.
3. Run the Pipeline
```bash
python main.py
```

## Evaluation Results
This project fulfills the requirements for the "Data Processing Mastery" class, achieving the goal of creating a functional and automated data pipeline within a 70-hour learning framework.
