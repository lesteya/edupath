.PHONY: up down migrate test-backend test-frontend lint

up:
	docker-compose up --build -d

down:
	docker-compose down

migrate:
	docker-compose exec backend python manage.py migrate

test-backend:
	cd backend && pytest

test-frontend:
	cd frontend && npm test -- --watchAll=false

lint:
	cd backend && flake8 --max-line-length=115
	cd frontend && npm run typecheck
