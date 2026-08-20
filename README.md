URL Shortener API

A simple URL shortener API built with FastAPI and PostgreSQL.

Download / Setup

1. Download or clone the project.
2. Open the project folder in VS Code or a terminal:

cd LOBB

3. Make sure PostgreSQL is installed and running.
4. Create the database:

CREATE DATABASE url_shortener;

5. Create and activate a Python virtual environment:

macOS / Linux

python3 -m venv .venv
source .venv/bin/activate

Windows

python -m venv .venv
.venv\Scripts\activate

6. Install the required dependencies:

pip install -r requirements.txt

7. Create a .env file in the project root with the PostgreSQL connection string:

DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/url_shortener

Replace username and password with the PostgreSQL credentials on the machine.

8. Start the API:

uvicorn app.main:app --reload

Access the API

API:

http://127.0.0.1:8000

Interactive Swagger documentation:

http://127.0.0.1:8000/docs

Endpoints

Create Short URL

POST /shorten

{
  "url": "https://www.example.com"
}

Returns:

{
  "short_url": "http://127.0.0.1:8000/Ab72xQ"
}

Redirect

GET /{short_code}

Opening the generated short URL redirects to the original URL.

Health Check

GET /health

Returns the API and database connection status.

Requirements

* Python 3.11+
* PostgreSQL 15+
* pip