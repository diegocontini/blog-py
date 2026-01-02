# Run

## Start PostgreSQL Database
First, start the PostgreSQL container:
```bash
docker-compose up -d
```

To stop the database:
```bash
docker-compose down
```

To stop and remove data:
```bash
docker-compose down -v
```

## Run the Application
To run this project, open the terminal and run this command:
```bash
uv run fastapi dev app/main.py
```
or 
```bash
uvicorn app.main:app --host 0.0.0.0 --port 80
```

django 
```bash
python ./manage.py runserver
```

# Database 

Create the migration:
```bash
python manage.py makemigrations
```

Run the migration:
```bash
python manage.py migrate
```

## Database Management

Connect to PostgreSQL container:
```bash
docker exec -it blog_postgres psql -U blog_user -d blog_db
```

View logs:
```bash
docker-compose logs -f postgres
```