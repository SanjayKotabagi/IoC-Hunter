from app import create_app, celery_app

app = create_app()
app.app_context().push()

from app.tasks import schedules
