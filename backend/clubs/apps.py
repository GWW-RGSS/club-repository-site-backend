from django.apps import AppConfig

class ClubsConfig(AppConfig):
    name = 'clubs'
    verbose_name = 'Activities'

    def ready(self):
        from . import signals
