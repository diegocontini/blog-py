from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from mysite.configure import configure_django

configure_django()
from app.routers import posts
from django.core.asgi import get_asgi_application
from mysite.asgi import django_app
from django.conf import settings
import django

app = FastAPI(debug=True)
app.include_router(posts.router)








app.mount("/django/static", StaticFiles(directory="static"), name="django-static")
app.mount("/django", django_app)


