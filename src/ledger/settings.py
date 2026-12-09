"""The settings of ledger, read from environment variables.

Each setting has a default for your laptop, so `uv run ledger` and
`uv run fastapi dev` work with nothing set. Docker Compose and the cloud give
other values. Secrets, such as the password of the database, are never written
here: they are only read from the environment.
"""

import os

# Where the data is: a SQLite file by default, PostgreSQL in Docker Compose.
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///ledger.db")

# The origins of the web pages that may call the API from a browser, as a list.
# By default, the two origins of the page in development, http://localhost:5500
# and http://127.0.0.1:5500; in the environment variable, separated by commas.
CORS_ORIGINS = os.environ.get(
    "CORS_ORIGINS", "http://localhost:5500,http://127.0.0.1:5500"
).split(",")
