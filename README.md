# Rapyuta Robotics QA Automation Assignment

This project automates UI and API testing for the TMDB Discover web application (https://tmdb-discover.surge.sh/popular) using Selenium WebDriver and Pytest frameworks.

---

## Functionality Covered

Dashboard Page Validation

Pagination(Switching b/w the pages)

Switching b/w tabs

Search Functionality

API Validation

Different browser Validation



## Project Structure

```
rr-qa-automation-assignment/
├── conftest.py            # Pytest setup and cross-browser fixture
├── utils/                 # Shared utilities and framework setup
│   ├── base.py            # Base page with common Selenium utilities
│   ├── constants.py       # URLs and static values
│   └── logger.py          # Logging setup for test run
├── tests/                 # Automated test scripts
│   ├── test_api_validation.py  # API tests
│   ├── test_home_page.py  # Home page and load tests
│   ├── test_pagination.py  # Switching b/w pages
│   ├── test_search.py     # Search movies
│   ├── test_Switch_tabs.py # Switching b/w tabs
│   └── __init__.py        # Package initialization
├── requirements.txt       # Python dependencies list
└── README.md              # Project documentation
```


## ⚙️ Setup Instructions

### Clone the repository:

```bash
git clone https://github.com/<your-username>/rr-qa-automation-assignment.git
cd rr-qa-automation-assignment
```

### Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows
```

### Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Tests

### 1. Run tests with default browser (Chrome):

```bash
pytest -v
```

### 2. Run tests in Firefox or Safari:

```bash
pytest -v --browser=firefox
pytest -v --browser=safari
```


## Known App Issues Noted During Testing

| Issue                    | Description                                         |
| ------------------------ | --------------------------------------------------- |
| Movie card is not clickable| unable to click the movie card |
| Web page becomes unresponsive | The web page becomes unresponsive, while refreshing the page|



---

Repository URL: [https://github.com/](https://github.com/)vemulagiribabu-cloud/rr-qa-automation-assignment
