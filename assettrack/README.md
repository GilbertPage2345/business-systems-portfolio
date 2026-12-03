# AssetTrack Analytics

**Employee Inventory & Data Integrity Management System**  
Portfolio project demonstrating business analysis, data quality, SQL, Python, and operational reporting.

> **Demo notice:** This project uses synthetic data and illustrative assumptions only. It is not affiliated with or based on identifiable employee data from any employer.

## Business problem
An organization manages employee inventory and offsite storage records. An audit identifies incomplete descriptions and repeated physical labels. The project demonstrates how an analyst can identify exceptions, quantify data quality, prioritize remediation, and recommend preventive controls.

## Features
- Executive dashboard with operational KPIs
- Searchable inventory explorer and CSV export
- Data quality assessment by category
- SQL-powered analysis using SQLite
- Issue backlog and duplicate-label review
- Methodology page with metric definitions and assumptions

## Technology
Python, Pandas, SQLite, SQL, Streamlit, Plotly.

## Run locally (Windows)
1. Install Python 3.10 or newer.
2. Extract this repository.
3. Open PowerShell in the project folder.
4. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

6. Launch the app:

   ```powershell
   py -m streamlit run app.py
   ```

7. Open the local URL printed in the terminal (usually http://localhost:8501).

## Deploy free with Streamlit Community Cloud
1. Create a GitHub repository and upload the project files.
2. Visit https://share.streamlit.io/ and sign in with GitHub.
3. Select the repository, branch, and `app.py`.
4. Deploy. The app will receive a public `streamlit.app` URL.

## Dataset and assumptions
The included CSV contains 200 synthetic inventory records for 100 fictional employees. It intentionally includes missing descriptions and repeated physical labels to demonstrate data-quality analysis.

The illustrative cost exposure uses an assumed $26 per missing description. This is a scenario assumption, not a verified saving or historical employer result. Replace it with a validated business assumption if adapting the model to a real organization.

## Suggested résumé description
**AssetTrack Analytics — Business Operations & Data Quality Analytics Project**
- Built a Python and Streamlit analytics application to assess inventory data quality across 200 synthetic records.
- Used SQL and Pandas to identify missing descriptions, repeated physical labels, and remediation backlog.
- Developed interactive KPI dashboards and downloadable exception reports to support operational decision-making.
- Documented metric definitions, assumptions, and recommended controls for improving data integrity.

Only claim tools and features you have personally tested and can explain in an interview.

## Expanded portfolio features
- Automated rules-based triage with duplicate-label and identifier mismatch checks.
- Remediation queue export and interactive scenario planning.
- Business requirements and interview guide in `docs/`.
- Automated regression tests: run `python -m pytest -q` from the project directory. GitHub Actions runs these tests on pushes and pull requests.

The automation is not a trained AI model. Scenario projections do not modify source records or represent observed improvement. The default cost assumption is editable in the sidebar. Python 3.12 is recommended for deployment.
