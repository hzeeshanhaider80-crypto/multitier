# Multi-Tier Guestbook with Docker Compose

A small guestbook web application split into three tiers, each running in its own container. Visitors type a message and it is saved in a database. One command starts the whole application on a local computer.

## Architecture

```
Browser (localhost:8080)
        |
   web: Nginx           reverse proxy
        |   frontend network
   app: Python Flask    application logic (served by Gunicorn)
        |   backend network
   db:  MySQL 8.4       data storage  -->  db_data volume
```

## Features

- Three separate services managed by Docker Compose
- Two networks, so the web server cannot reach the database directly
- Named volume, so data survives container restarts
- Health checks, so services start in the correct order
- Passwords kept in a `.env` file that is not committed to Git
- Application runs as a non-root user inside its container

## Project Structure

```
multitier/
├── app/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
├── db/
│   └── init.sql
├── nginx/
│   └── default.conf
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (includes Docker Compose)
- [Git](https://git-scm.com/)

## Getting Started

1. Clone the repository and enter the folder:

   ```bash
   git clone <your-repository-link>
   cd <repository-folder>
   ```

2. Create a file named `.env` in the project root and set your own passwords:

   ```
   DB_NAME=guestbook
   DB_USER=guest
   DB_PASSWORD=your_password
   DB_ROOT_PASSWORD=your_root_password
   ```

3. Build and start the application:

   ```bash
   docker compose up -d --build
   ```

4. Check that the services are running:

   ```bash
   docker compose ps
   ```

5. Open <http://localhost:8080> in your browser.

## Useful Commands

| Task | Command |
|---|---|
| View logs | `docker compose logs -f` |
| Check the configuration | `docker compose config` |
| Rebuild after code changes | `docker compose up -d --build` then `docker compose restart web` |
| Stop the application | `docker compose down` |
| Stop and **delete all data** | `docker compose down -v` |

## Back Up the Database

```bash
docker compose exec -T db sh -c 'mysqldump --no-tablespaces -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DATABASE"' > backup.sql
```

## Testing Checklist

| Test | Action | Expected result |
|---|---|---|
| Application works | Save a message | It appears in the list |
| Data persists | `docker compose down`, then `docker compose up -d` | The message is still there |
| Database failure | `docker compose stop db` | The page shows an error |
| Recovery | `docker compose start db` | The page works again after a short wait |

## Troubleshooting

| Problem | Fix |
|---|---|
| Cannot connect to Docker | Start Docker Desktop and wait until it is ready |
| Port 8080 is already in use | Change the port mapping to `"8081:80"` in `docker-compose.yml` |
| `502 Bad Gateway` | Run `docker compose restart web` |
| Changes to `init.sql` have no effect | The script runs only when the database volume is empty |

## What This Project Demonstrates

- Writing a Dockerfile
- Orchestrating several containers with Docker Compose
- Using Nginx as a reverse proxy
- Container networking, volumes and health checks
- Managing configuration with environment variables

## Note

This is a learning project for local use. It is not hardened for production.
