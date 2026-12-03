# DoctorsToday

## Business problem and intended users
Commercial product retrospective + independent scheduling lab. Designed for operational staff, managers and technical reviewers.

## Workflow
Manual appointment coordination → practice-specific slot selection → conflict validation

## Architecture
Practice → slot → unique booking constraint → confirmation

## Setup and demonstration
Open case-study.html; run py app.py and visit http://127.0.0.1:8020.

## Validation
5 automated scheduling tests.

## Exception scenarios
Duplicate slot, duplicate reference, wrong practice, blank reference.

## Data and limitations
Historical claims self-reported; original backend unavailable. New lab is independent, not original code; no real dates, authentication or patient data.

## Acceptance criteria
Demonstrate the normal workflow, an exception and its resulting record or report. Explain data provenance and limitations. No production claims.

## Documented workflow release
Source: supplied Kimura appointment walkthrough, pages 1–8. Historical screenshots are cropped to exclude private browser and contact details; original PDF is not distributed. Page 7 reports a missing administrative appointment record; cause and fix are unknown. `workflow.html` is an offline simulation; `py app.py` serves the same workflow with SQLite persistence at http://127.0.0.1:8020/. Run `py -m unittest discover -v` for legacy and new tests. The new backend uses `workflow.db`, separate from the legacy scheduler. Fixed fictional contacts only; no real booking, authentication, SMS or external service. Practice filter is not access control.
