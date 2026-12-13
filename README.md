# DemoBlaze Web and API Test Automation Framework

Python Playwright and Pytest automation framework for DemoBlaze web UI and Restful Booker API testing, including Page Object Model, HTML reports, smoke/regression suites, and MySQL result storage.

- **UI under test:** https://www.demoblaze.com (login, products, cart, checkout)
- **API under test:** https://restful-booker.herokuapp.com (create, read, update, delete bookings)

## What is covered
- Test cases in `docs/test_cases.csv`
- UI tests with the Page Object pattern, fixtures and parametrization
- API tests: status codes, response data, authentication token, negative cases
- Test results saved to MySQL, with SQL queries in `sql/queries.sql`
- HTML report with screenshots on failure

## Setup
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

## Run the tests
```bash
pytest                       # everything
pytest -m smoke              # smoke tests only
pytest tests/api             # API tests only
pytest --headed              # watch the browser
```
The report is saved to `reports/report.html`.

## Save results to MySQL (optional)
```bash
mysql -u root -p < sql/schema.sql
export DB_HOST=localhost DB_USER=root DB_PASS=yourpassword DB_NAME=qa_results
pytest
```
Then run the queries in `sql/queries.sql`.

## Folder structure
```
pages/       page objects (login, inventory, cart, checkout)
tests/ui/    UI tests
tests/api/   API tests
utils/       database helper
sql/         schema and queries
docs/        manual test cases
```

## Results
Add a screenshot of `reports/report.html` here after your first run.
