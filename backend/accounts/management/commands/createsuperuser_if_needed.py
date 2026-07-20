from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create demo admin user if it doesn't exist"

    def handle(self, *args, **kwargs):
        User = get_user_model()

        if User.objects.filter(username="admin").exists():
            self.stdout.write(self.style.SUCCESS("Demo admin already exists."))
            return

        User.objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="000",
        )

        self.stdout.write(self.style.SUCCESS("Demo admin created."))