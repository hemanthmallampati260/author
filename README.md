# Dashboard-ARM
A dashboard for tracking CS papers and offer relevant analytics about them or their subject


# Minimum requirements for running the project on a non-ARM device, which has to simulate the architecture:
RAM: 10GB with running 8 async scrapers -> 5GB browsing the project
Storage: ~20GB for storing :
~10k papers (abstracts, not full papers) 
KeyBERT model
DistilBART model

# Start - With Docker
Run the ```docker-compose up --build``` command to build the image

# Start - Without Docker/Locally
    Step I: Setting up the dependencies and project:
        1. Clone repo and open terminal
            git clone <https://github.com/LeancuIoanCristian/Dashboard-ARM.git>
            cd <Dashboard-ARM>

        2. Create a virtual environment
            python -m venv venv
            source venv/bin/activate     # Linux/macOS
            venv\Scripts\activate        # Windows PowerShell

        3. Install requirements
            pip install --upgrade pip setuptools wheel
            pip install -r requirements.txt

    Step II: Setting up PostgreSQL locally:
        1. Install PostgreSQL

        On Ubuntu/Debian: sudo apt install postgresql postgresql-contrib
        On macOS (Homebrew): brew install postgresql
        On Windows: Download from https://www.postgresql.org/download/

        2. Create a database and user
        Open psql (PostgreSQL shell): sudo -u postgres psql
        Then run:
            CREATE DATABASE dashboard_db;
            CREATE USER cs_user WITH PASSWORD 'cs_pass';
            ALTER ROLE cs_user SET client_encoding TO 'utf8';
            ALTER ROLE cs_user SET default_transaction_isolation TO 'read committed';
            ALTER ROLE cs_user SET timezone TO 'UTC';
            GRANT ALL PRIVILEGES ON DATABASE dashboard_db TO cs_user;
            \q

    Step III. Configure environment variables
        Create a file .env in your project root (same folder as manage.py) with:
        DJANGO_SETTINGS_MODULE=dashboard.settings
            POSTGRES_DB=dashboard_db
            POSTGRES_USER=cs_user
            POSTGRES_PASSWORD=cs_pass
            POSTGRES_HOST=localhost
            POSTGRES_PORT=5432

        Or export them in your shell:
            export DJANGO_SETTINGS_MODULE=dashboard.settings
            export POSTGRES_DB=dashboard_db
            export POSTGRES_USER=cs_user
            export POSTGRES_PASSWORD=cs_pass
            export POSTGRES_HOST=localhost
            export POSTGRES_PORT=5432

    Step IV: Setting up and run Kafka + Zookeeper
        Install Kafka locally
            Download Kafka binaries 3.7.0 from Apache Kafka Downloads
         Extract it and start services:
                - In terminal under the extracted zookeeper folder/directory run: cp conf/zoo_sample.cfg conf/zoo.cfg
                - Start Zookeeper: bin/zkServer.sh strat-foreground
                - Start Kafka: bin/kafka-server-start.sh config/server.properties

            Default ports: Zookeeper → 2181, Kafka → 9092

    Step V: Initialize database
        Once Postgres and env vars are ready:
            python manage.py makemigrations
            python manage.py migrate
            python manage.py collectstatic --noinput

    Step VI: Run the Django application
        python manage.py runserver
        http://127.0.0.1:8000

    Step VII: Run the scraper manually
        python -m dashboard_app.webscraper (make sure Kafka is running.)
