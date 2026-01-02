# to mount Django
import os
import django


def configure_django():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
    django.setup()