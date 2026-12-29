# EMI Calculator

A containerized Equated Monthly Instalment (EMI) Calculator built with Python Flask and PostgreSQL. The application calculates monthly loan repayments, total payment, and total interest, while storing calculation history in a PostgreSQL database.

## Technologies Used

- **Python 3.14** – Application programming language
- **Flask** – Web application framework
- **PostgreSQL 18** – Relational database
- **SQLAlchemy** – Database ORM
- **Docker** – Application containerization
- **Docker Compose** – Multi-container orchestration
- **HTML and CSS** – User interface

## Architecture

The application consists of two services:

1. **Web service:** Runs the Flask application and handles user requests and EMI calculations.
2. **Database service:** Runs PostgreSQL and stores calculation records.

Docker Compose manages both services on a shared network. The Flask application connects to PostgreSQL using the database service name `db`.

A named Docker volume, `postgres_data`, stores PostgreSQL data so calculation history remains available when containers are stopped and recreated.

## Project Structure

```text
emi-calculator/
├── app.py
├── models.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── .gitignore
├── .env.example
├── static/
├── templates/
└── screenshots/
```

## Prerequisites

- Docker Engine
- Docker Compose
- Git

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Emmalex22/docker-assignment.git
cd docker-assignment
```

### 2. Configure environment variables

Create your local environment file from the example:

```bash
cp .env.example .env
```

Edit `.env` and provide your own database credentials:

```dotenv
POSTGRES_USER=your_database_username
POSTGRES_PASSWORD=your_database_password
POSTGRES_DB=your_database_name
```

Do not commit your `.env` file to GitHub.

### 3. Build and start the application

```bash
docker compose up --build -d
```

Docker Compose builds the Flask image, starts PostgreSQL, waits for the database health check, and then starts the web application.

### 4. Access the application

Open your browser and visit:

```text
http://localhost:5000
```

### 5. Check running services

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs web
```

## Docker Hub Image

The application image is publicly available on Docker Hub:

**Repository:** https://hub.docker.com/r/emmalex22/emi-calculator

Pull the published image:

```bash
docker pull emmalex22/emi-calculator:latest
```

## Data Persistence

PostgreSQL uses a named Docker volume called `postgres_data`, mounted at `/var/lib/postgresql`.

This volume keeps database records separate from the lifecycle of the database container. Stopping or recreating containers does not automatically remove the stored calculation history.

To stop the services:

```bash
docker compose down
```

To start them again:

```bash
docker compose up -d
```

**Note:** Avoid `docker compose down -v` when you want to preserve the database volume, because that command removes the Compose-managed volume.

## Container Networking

Docker Compose creates a shared bridge network called `emi-network`.

Both services connect to this network. The Flask application reaches PostgreSQL through the hostname `db` on port `5432`, rather than using `localhost`.

## Screenshots

The `screenshots/` directory contains evidence of the Docker implementation:

| Screenshot | Description |
|---|---|
| docker-images.png | Built application and PostgreSQL images |
| dockerhub-repository.png | Published public Docker Hub repository |
| docker-volumes.png | Docker volumes |
| docker-network.png | Docker networks |
| docker-compose.png | Running Compose services |

## Learning Outcomes

This project demonstrates practical experience with:

- Building and containerizing a Python web application.
- Configuring and running multiple services with Docker Compose.
- Connecting application and database containers through a Docker network.
- Managing environment variables without exposing credentials.
- Persisting database records with named Docker volumes.
- Building, tagging, and publishing Docker images to Docker Hub.

## Author

**Emmalex22**
