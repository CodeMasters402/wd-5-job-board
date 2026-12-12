# LinkedIn draft — WD-5 (draft only, not posted)

Built HireBoard — a job board with applicant tracking — as project 15 of my portfolio series.

Employers post jobs, candidates apply with a CV upload, and every application moves through a five-stage pipeline: applied → screening → interview → offer. The backend is Django REST with JWT auth (only employers can change a candidate's status) and full Swagger/OpenAPI docs. The frontend is Next.js with live search and type filters, and it falls back to seed data when the API is offline so the demo never looks broken.

PostgreSQL in production, SQLite locally, 7 tests across both sides, and a seed command that loads 6 jobs and a realistic pipeline in one step.

Next: an employer dashboard for drag-and-drop stage moves, then deploy.

#Django #Nextjs #WebDevelopment #BuildInPublic
