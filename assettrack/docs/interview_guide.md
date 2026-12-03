# Interview preparation

## Project overview
AssetTrack is a synthetic inventory analytics demonstration inspired by a business operations reconciliation problem. It uses pandas for validation, SQLite for query-based analysis, Plotly and Streamlit for reporting, and deterministic rules for exception triage. The baseline contains 200 records, 100 fictional employees and 40 missing descriptions. At the default $26 assumption, exposure is $1,040, not realized savings.

## Questions to practice
- Why is completeness different from accuracy? A populated field can still be wrong.
- How are duplicates identified? Nonblank labels are checked across all records; both rows in a collision are flagged.
- Why SQL and Python? SQL provides reproducible aggregations; Python supports normalization, validation and presentation.
- Is this machine learning? No. The triage is deterministic and explainable. A future ML classifier would require labeled examples, evaluation and human oversight.
- How would you deploy securely? Use authentication, least privilege, approved data storage, audit logging and testing with authorized data.

## Résumé wording (after reviewing and running the project)
AssetTrack Analytics | Business Intelligence & Data Quality Portfolio
- Developed a Python/SQL inventory analytics prototype assessing 200 synthetic records and identifying 40 missing descriptions.
- Implemented interactive KPI reporting, exception prioritization, downloadable remediation queues and adjustable cost scenarios.
- Documented business requirements, data-quality rules and automated regression tests.

This project was developed with AI assistance. Be transparent about that and explain the implementation you have personally reviewed.
