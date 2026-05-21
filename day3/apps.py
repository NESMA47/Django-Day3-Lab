from django.apps import AppConfig

class Day3Config(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'day3'

    def ready(self):
        from django.contrib.auth import get_user_model
        User = get_user_model()
        if not User.objects.filter(username='root').exists():
            User.objects.create_superuser('root', 'root@example.com', 'root')