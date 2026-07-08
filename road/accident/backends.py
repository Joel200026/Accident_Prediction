from django.contrib.auth.backends import BaseBackend
from .models import roads  # Import your custom user model

class CustomAuthBackend(BaseBackend):
    def authenticate(self, request, username=None, password=None):
        try:
            user = roads.objects.get(username=username)
            print(f'user: {user}')
            if user.password == password:
                return user
            else:
                return None
        except roads.DoesNotExist:
          return None