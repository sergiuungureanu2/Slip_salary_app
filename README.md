# Slip_salary_app
A salary management system built with PostgreSQL, RESTful APIs, and file generation utilities for automated salary reporting. The application manages employees’ salary data, generates CSV summaries for managers and password-protected PDF payslips for employees, and handles email distribution and archival of all generated reports.
[Slip Salary App]

## Project Description

Slip Salary App is a web application designed to manage employee salary slips, generate PDF reports, and send them via email. The app provides features for employee and manager management, salary calculations, and report generation. It is built using Python and leverages FastAPI for the backend, with a PostgreSQL database for data storage.

## How to Run the Project Locally

1. **Clone the repository:**
	```
	git clone <repository-url>
	cd slip_salary_app
	```

2. **Create and activate a virtual environment:**
	```
	python -m venv venv
	venv\Scripts\activate
	```

3. **Install dependencies:**
	```
	pip install -r requirements.txt
	```

4. **Set up PostgreSQL database:**
	 - You can either install PostgreSQL locally **or** use Docker Compose to run a PostgreSQL container:
		 - To use Docker Compose, run:
			 ```
			 docker-compose up db
			 ```
		 - This will start a PostgreSQL database with:
			 - Database: `slipsalarydb`
			 - User: `postgres`
			 - Password: `postgres`
			 - Port: 5432
	 - Update the database connection string in `app/database.py` if needed.

5. **Seed the database (optional, for initial data):**
	```
	python app/seed.py
	```

6. **Run the application:**
	```
	uvicorn app.main:app --reload
	```

7. **Access the API:**
	- The API will be available at `http://localhost:8000`.
	- Swagger documentation is available at `http://localhost:8000/docs`.

## Requirements

- Python 3.8+
- PostgreSQL

## Project Structure

- `app/` - Main application code
  - `models/` - Database models
  - `repositories/` - Data access logic
  - `routes/` - API endpoints
  - `utils/` - Utility functions (PDF, email, CSV, etc.)
  - `database.py` - Database connection setup
  - `main.py` - FastAPI app entry point
  - `seed.py` - Script to seed the database
- `Dockerfile` - (optional, for containerization)
- `docker-compose.yml` - (optional, for containerization)
- `requirements.txt` - Python dependencies

## Notes

- Make sure PostgreSQL is running and the connection string is correct before starting the application.

