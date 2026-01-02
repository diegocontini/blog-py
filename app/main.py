from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routers import posts
from django.core.asgi import get_asgi_application
from mysite.asgi import django_app

app = FastAPI(debug=True)



# app.include_router(posts.router)

# routers
# fastapi_app.include_router(health_router, tags=["health"], prefix="/health")

# to mount Django
app.mount("/django/static", StaticFiles(directory="static"), name="django-static")
app.mount("/django", django_app)


