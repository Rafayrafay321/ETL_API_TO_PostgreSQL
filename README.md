# Yelp Business Data ETL Pipeline

This project implements an ETL (Extract, Transform, Load) pipeline for Yelp business data using the Yelp Fusion API.

## Project Structure

```
ylp_API_ETL/
├── __init__.py
├── api/
│   ├── __init__.py
│   ├── api_request.py
│   ├── auth.py
│   └── businesssearch.py
├── database/
│   ├── __init__.py
│   ├── databasedriver.py
│   └── queries.py
├── config.ini.template
├── requirements.txt
└── driver.py
```

## Setup Instructions

1. Clone the repository:
```bash
git clone <your-repo-url>
cd ylp_API_ETL
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/Scripts/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure the application:
   - Copy `config.ini.template` to `config.ini`
   - Edit `config.ini` with your:
     - Yelp API credentials
     - Database connection details

## Usage

Run the ETL pipeline:
```bash
python driver.py
```

## Dependencies

- Python 3.x
- psycopg (PostgreSQL adapter)
- requests (HTTP library)
- configparser (INI file parser)

See `requirements.txt` for complete list of dependencies.

## Configuration

The `config.ini` file should contain:

```ini
[database]
dbname = yelp_businesses
host = localhost
port = 5432
user = your_username
password = your_password

[api]
client_id = your_client_id
key = your_api_key
url = https://api.yelp.com/v3/businesses/search
```

## Notes

- Never commit `config.ini` with real credentials
- Use `config.ini.template` as a template for configuration
- The `.gitignore` file is set up to exclude sensitive data