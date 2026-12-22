# Agentic AI Assistant — Cloud Deployment Project

## Project Description

An Agentic AI web application developed using Python, Flask, Google Gemini API and MySQL. The application accepts natural-language instructions and uses registered Python functions to perform selected tasks.

## Main Features

- AI-powered natural-language interaction.
- Gemini automatic function calling.
- Mathematical calculations.
- Unit conversions.
- Text analysis.
- Interaction history storage.
- History retrieval and searching.
- Server-time retrieval.
- Browser-based interface.
- Cloud deployment on AWS EC2.

## Project Technologies

- Python
- Flask
- Google Gemini API
- Google GenAI SDK
- MySQL
- Apache
- Gunicorn
- Ubuntu Server
- AWS EC2
- HTML, CSS and JavaScript

## Installation Requirements

1. Python 3.
2. MySQL Server.
3. A Google Gemini API key.
4. Required Python packages.
5. Ubuntu/Linux environment or another compatible development environment.

## Installation

Create and activate a Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the required environment variables using `.env.example` as a reference.

Create the MySQL database and table using `schema.sql`, and configure the dedicated database user.

Start the application for local development:

```bash
python app.py
```

Open the application at:

`http://127.0.0.1:5000/`

## Production Deployment

The application was deployed on AWS EC2 Ubuntu Server.

Gunicorn was configured through systemd, while Apache was configured as the reverse proxy.

The production application uses the local Gunicorn address:

`127.0.0.1:5000`

## Security

- API credentials are stored in environment variables.
- The real `.env` file is excluded from the source package.
- MySQL uses a dedicated restricted account.
- Gunicorn and MySQL are not publicly exposed.
- SSH access is restricted through cloud firewall configuration.

## Testing

The following live application tests were verified:

- Calculator: 847 × 29 = 24,563.
- Unit conversion: 15 km = 15,000 m.
- Public homepage accessibility.
- MySQL interaction-history storage.
- Existing Student Management application accessibility.

## Developer Note

This project package should be compared against the deployed source before final submission. Environment-specific settings and credentials must be configured separately.