# Run
To run this project, open the terminal and run this command:
```
uv run fastapi dev app/main.py
```
or 
```
uvicorn app.main:app --host 0.0.0.0 --port 80
```

django 
```
python ./manage.py runserver                               

```

# Database 

Create the migration
```
python manage.py makemigrations
```

Run the migration
```
python manage.py migrate
```