# FieldOps waiting room control
Open fieldops.html for a resettable browser sandbox, or run `py queue_server.py` and open http://127.0.0.1:8030 for the same interface backed by SQLite. No dependencies. Use fictional A-numbers only. Stop with Ctrl+C.

## Demonstration
Select N-400 and Supervisor assistance; enter a fictional reason and issue a ticket. Try Start interview (blocked). Confirm assistance and transfer to interview ready. Start and complete. Repeat with I-485 / attorney and I-130 / interpreter. Browser mode can simulate 65 minutes to show an alert. Print ticket contains category, reference and arrival time only. Inspect event history and export JSON. The ticket identifier and original arrival persist through transfer. Appointment slots are illustrative, not actual schedules or confirmation of service eligibility.

## Design
Q-Flow-inspired category queues, not a replica or integration. appointments (one scheduled fictional A-number per row) -> tickets (unique appointment foreign key) -> events (many per ticket). Registration and transitions commit together. A waiting ticket is not formal interview check-in. The 60-minute alert is elapsed time since physical arrival, not an actual USCIS rule or automatic denial. Current prototype supports one waiting category at a time, not simultaneous blockers or queue-to-queue transfers. Resolution transfers directly to interview readiness; real staff would verify all remaining requirements. Roles in the event log are simulated, not authenticated. No public deployment, live supervisor push, real data, printer integration, or existing LegalOps database integration. Legacy application omitted from this edition.

## Validation
Executed four SQLite queue lifecycles (supervisor, attorney, interpreter, ready), three premature start rejection checks, and verified 18 event rows. Browser visual testing not performed.

## Visual service design
Open `impact.html` for before/after diagrams, capacity calculator, queue simulation and public display concept. Initial handoff notes remain required for assistance tickets. Confirming assistance does not require resolution notes; the action is logged automatically.

Registration update: select A-number, appointment type and original scheduled time independently. All three must match the fictional roster; arrival time remains automatic.

## Operations intelligence
Open operations.html directly for sample metrics, or run `py queue_server.py` and visit http://127.0.0.1:8030/operations.html for actual SQLite metrics. Questions are routed by supported keywords, not an LLM or arbitrary SQL. The forecast uses a deterministic synthetic 35-day dataset, hourly means trained on 28 days and MAE on seven held-out days. Capacity slider projects backlog. No real historical data or production forecast validation. Browser sample metrics are separate from browser queue state.
