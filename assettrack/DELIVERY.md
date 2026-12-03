# AssetTrack Analytics

## Business problem and intended users
Data quality & operational intelligence. Designed for operational staff, managers and technical reviewers.

## Workflow
Manual spreadsheet audit → automated flags → remediation queue

## Architecture
CSV → Pandas validation → SQLite analysis → Streamlit dashboard / CSV report

## Setup and demonstration
Install requirements.txt in a virtual environment; py -m streamlit run app.py; py reconcile.py.

## Validation
2 automated tests; batch run: 200 records, 54 flagged, 40 missing descriptions.

## Exception scenarios
Duplicate labels, missing descriptions, mismatched identifiers.

## Data and limitations
Synthetic inventory; $26 assumed cost per missing description, $1,040 modeled exposure.

## Acceptance criteria
Demonstrate the normal workflow, an exception and its resulting record or report. Explain data provenance and limitations. No production claims.
