# IoC Hunter - Automated Threat Intelligence & Sweeping

IoC Hunter is a production-grade web application designed for Security Operations Centers (SOC). It automates the process of fetching, normalizing, and sweeping Indicators of Compromise (IoCs) across SIEM platforms using AI-powered query generation.

![IoC Hunter Logo Placeholder](https://via.placeholder.com/800x200.png?text=IoC+Hunter+-+Automated+Threat+Intelligence)

## Features

- **Manual AI-Powered Sweeps**: Input an IoC (IP, Domain, Hash, URL) and let the AI engine (powered by Groq) automatically generate optimized SIEM queries (e.g., for Splunk) and execute them.
- **Automated Threat Feeds**: Periodically fetches and normalizes IoCs from sources like AbuseIPDB and AlienVault OTX.
- **Risk Scoring**: Automatically scores IoCs based on severity and recurrence across multiple intelligence feeds.
- **Background Orchestration**: Built-in Celery workers handle heavy lifting asynchronously, ensuring the UI remains responsive while executing long-running sweeps.
- **Premium Dashboard**: A stunning, dark-mode glassmorphic interface that provides a real-time overview of active threats and system status.
- **Extensible Architecture**: Modular design allowing easy integration of new SIEM connectors (QRadar, Elastic) or threat feed sources.

## Technology Stack

- **Backend**: Python 3.11+, Flask
- **Database**: SQLite (via SQLAlchemy, easily swappable to PostgreSQL)
- **Task Queue**: Celery with Redis broker
- **AI Engine**: Groq API (e.g., Llama 3) for query generation
- **Frontend**: Custom HTML/CSS (Glassmorphism, Dark Theme) with Vanilla JS

## Architecture Overview

1. **Flask Application Factory**: Handles routing and API endpoints.
2. **Services**:
    - `ai_query_builder.py`: Interfaces with Groq to translate raw IoCs into SIEM search syntax.
    - `threat_feed.py` & `ioc_service.py`: Ingests and scores intelligence.
    - `sweep_engine.py`: Orchestrates the AI query and SIEM execution lifecycle.
3. **SIEM Connectors**: Abstracted classes (`base.py`, `splunk.py`) to interface with security products (currently features a mock Splunk connector for demonstration).

## Local Setup & Installation

### Prerequisites

- Python 3.8 or higher
- Redis Server (Required for Celery task management)
- Groq API Key

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/ioc-hunter.git
cd ioc-hunter
```

### 2. Set up Virtual Environment
```bash
python -m venv venv
# On Windows
.\venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configuration
Create a `.env` file in the root directory (or rename `.env.example` if available) and add your configurations:

```env
FLASK_APP=run.py
FLASK_ENV=development
SECRET_KEY=your-secret-key
SQLALCHEMY_DATABASE_URI=sqlite:///ioc_hunter.db
REDIS_URL=redis://localhost:6379/0

# Groq API Configuration
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama3-70b-8192

# SIEM Configuration
MOCK_SIEM=True
SPLUNK_HOST=https://localhost:8089
SPLUNK_USERNAME=admin
SPLUNK_PASSWORD=changeme
```

### 5. Start Redis
Make sure your Redis server is running.
- **Docker**: `docker run -d -p 6379:6379 redis`
- **Linux**: `sudo systemctl start redis`

### 6. Run the Celery Worker
In a new terminal window (with the virtual environment activated):
```bash
celery -A celery_worker.celery_app worker --loglevel=info
```
*(To enable periodic threat feed fetching, append the `-B` flag to start the beat scheduler.)*

### 7. Run the Flask Server
In your main terminal window:
```bash
python run.py
```

### 8. Access the Application
Navigate to [http://127.0.0.1:5000](http://127.0.0.1:5000) in your web browser.

## Roadmap
- [ ] Implement actual Splunk SDK integration.
- [ ] Add QRadar (AQL) and Elastic (KQL) support to the AI prompt generator.
- [ ] Migrate default database to PostgreSQL for production readiness.
- [ ] Add user authentication and role-based access control (RBAC).

## License

This project is licensed under the MIT License - see the LICENSE file for details.
