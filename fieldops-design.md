# FieldOps Intelligence — design notes

The central entity is an appointment, not a generic legal matter. Reception records arrival; attorney and supervisory blockers are independent; an officer can begin only after release. The browser demo is a standalone JavaScript state machine, not a connection to the legacy Python backend. Role changes are simulated, not authentication. All policy excerpts are fictional. No external messages are sent.

Acceptance criteria: routine appointment completes without review; attorney hold blocks release; requested supervisor review blocks release until resolved; both blockers must clear independently; invalid transitions do not create audit events; reset starts a new synthetic scenario; export contains the actual session events. The original Python/SQLite capstone remains included for technical inspection, with its original modules and limitations. This release does not migrate that backend.
