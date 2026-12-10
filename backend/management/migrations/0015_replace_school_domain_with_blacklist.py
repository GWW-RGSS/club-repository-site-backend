from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('management', '0014_remove_phone_and_location'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='sitesettings',
            name='school_domain',
        ),
        migrations.AddField(
            model_name='sitesettings',
            name='blacklist_domain',
            field=models.TextField(
                blank=True,
                default='',
                help_text='Email domains that cannot register. Separate multiple domains with commas or new lines.',
                max_length=500,
                verbose_name='Blacklisted Email Domains',
            ),
        ),
    ]
