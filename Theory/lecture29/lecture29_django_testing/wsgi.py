import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lecture29_django_testing.settings")
application = get_wsgi_application()
