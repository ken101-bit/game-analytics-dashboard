# Game Analytics Dashboard

A full-stack web application for managing and analyzing
player performance statistics, deployed on AWS EC2.

## Features

- Create, retrieve, update, and delete player records (CRUD).
- Dynamic dashboard displaying aggregate player statistics.
- Player search and filtering.
- Persistent SQLite database.
- Frontend and backend input validation.
- Loading states and error handling.
- Application logging.
- Responsive dashboard design.

## Technology Stack

### Backend
- Python
- FastAPI
- Pydantic
- SQLite
- Uvicorn

### Frontend
- HTML
- CSS
- JavaScript
- Fetch API

### Testing
- Pytest
- HTTPX
- Pytest-cov

### Infrastructure
- AWS EC2
- Ubuntu Linux
- SSH tunneling
- systemd
- Git and GitHub

## System Architecture

```text
Browser
   |
   | SSH Tunnel
   v
AWS EC2 (Ubuntu Linux)
   |
   v
Uvicorn / FastAPI
   |
   +-- HTML, CSS, JavaScript
   |
   +-- REST API
          |
          v
      SQLite Database
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /database/players | Retrieve all players |
| GET | /database/players/{id} | Retrieve a player |
| POST | /database/players | Create a player |
| PUT | /database/players/{id} | Update a player |
| DELETE | /database/players/{id} | Delete a player |
| GET | /dashboard | Display dashboard |

## Testing

- 25 passing automated tests.
- 88% backend statement coverage.
- Input validation testing.
- CRUD lifecycle testing.
- Database integration testing.
- HTTP response testing.

Run the test suite:

```bash
# Execute tests and measure backend coverage
python -m pytest --cov=main --cov-report=term-missing
```

## Installation

```bash
# Clone the repository
git clone https://github.com/ken101-bit/game-analytics-dashboard.git

# Enter the project directory
cd game-analytics-dashboard

# Create a Python virtual environment
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on Linux:

```bash
source .venv/bin/activate
```

```bash
# Install project dependencies
pip install -r requirements.txt

# Initialize a new database (run only once)
python database.py

# Start the application
uvicorn main:app --host 127.0.0.1 --port 8000
```

Open the dashboard at:

http://127.0.0.1:8000/dashboard

## Cloud Deployment

The application is deployed on AWS EC2 using Ubuntu Linux.

- Secure remote access through SSH.
- Private application access through SSH tunneling.
- Persistent application execution through systemd.
- Automatic application startup after server reboot.
- Automatic restart following application failure.
- Centralized service logs through the Linux journal.

### Service Management

```bash
# Check application status
sudo systemctl status game-dashboard

# Restart the application
sudo systemctl restart game-dashboard

# Monitor application logs
sudo journalctl -u game-dashboard -f
```

## Security Practices

- Parameterized SQL queries.
- Backend input validation.
- Safe DOM manipulation to mitigate XSS.
- Environment-based configuration.
- SSH key authentication.
- Application execution as a non-root user.
- Database files and secrets excluded from version control.

## Future Improvements

- User authentication and authorization.
- PostgreSQL integration.
- Docker containerization.
- CI/CD automation.
- HTTPS and public deployment.
- Automated database initialization.
- Advanced monitoring and observability.

## Project Status

Version 1.0 — Completed and deployed on AWS EC2
for private access.