# Project Name: EdTech Platform Web Application

## Overview
The objective of this project is to automate the testing of the web application https://www.guvi.in by simulating user actions and validating key UI functionalities. This includes verifying page behavior, accessibility of critical elements, navigation flows, and login functionalities.

## Project Architecture
The project follows a modular and maintainable structure:
project-root/
│
├── tests/ # Test cases organized by feature/module
│ ├── test_login.py
│ ├── test_home_page.py
│ └── test_checkout.py
│
├── pages/ # Page Object Model (POM) classes
│ ├── login_page.py
│ ├── home_page.py
│ └── checkout_page.py
│
├── utils/ # Utilities (helpers, configurations, constants)
│ ├── config.py
│ └── logger.py
│
├── reports/ # Test reports (Allure/HTML reports)
│
├── requirements.txt # Python dependencies
├── pytest.ini # Pytest configuration
├── conftest.py # Fixtures (setup/teardown, browser setup, etc.)
└── README.md # Project documentation


---

## ✨ Features
- ✅ Automated testing using **Pytest + Selenium**  
- ✅ Page Object Model (POM) design for maintainability  
- ✅ Supports cross-browser testing (Chrome, Firefox, Edge)  
- ✅ Allure / HTML reporting  
- ✅ Configurable test data (Data-driven approach)  
- ✅ CI/CD integration with GitHub Actions / Jenkins  

---

## 🚀 Installation & Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/your-repo.git
   cd your-repo

2. Create & activate virtual environment

python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate      # Windows

Install dependencies
pip install -r requirements.txt

Running Tests

Run all tests:

pytest -v


Run with HTML report:

pytest --html=reports/report.html --self-contained-html


Run with Allure report:

pytest --alluredir=reports/allure-results
allure serve reports/allure-results

Configuration

Update utils/config.py to set:

Base URL

Browser type

Credentials

📊 Reporting

HTML Reports: Stored in reports/report.html

Allure Reports: Run allure serve to generate interactive reports
