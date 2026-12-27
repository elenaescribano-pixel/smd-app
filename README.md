<p align="center">
  <img src="assets/banner.svg" alt="smd-app banner" width="100%" />
</p>

![built with: Python and FastAPI](https://img.shields.io/badge/built%20with-Python%20and%20FastAPI-F97316?style=flat&labelColor=FFF3E6&color=F97316)

# smd-app

Personal finance ledger for the command line: balances, spending and monthly reports from a CSV file.

## Run it

    uv run ledger balance
    uv run ledger spending

## Run it with Docker

The API, a PostgreSQL database and the web page run in three containers with Docker Compose.

1. Create the file `.env` from the example, and choose your own password (`.env` is never committed):

       cp .env.example .env

2. Build the image of the API and start the three services:

       docker compose up --build

3. Open the page at http://localhost:8080. The API answers at http://localhost:8000/api, and its documentation is at http://localhost:8000/docs.

To load the transactions of the CSV file into PostgreSQL, run in another terminal:

    DATABASE_URL=postgresql://ledger:<your password>@localhost:5432/ledger uv run ledger import

`docker compose down` stops the services and keeps the data in the volume `pgdata`; `docker compose down -v` also deletes the data.

## Roadmap

- Monthly report of income and spending
- A database instead of a CSV file
- A web API and a dashboard



## Author

elenaescribano-pixel
