.PHONY: test api dashboard compose-up

test:
	pytest -q

api:
	uvicorn apps.api.main:app --reload --port 8000

dashboard:
	streamlit run apps/dashboard/dashboard.py

compose-up:
	docker compose up --build
