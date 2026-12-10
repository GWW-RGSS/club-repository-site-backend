from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('management', '0013_project_verbose_names'),
    ]

    operations = [
        migrations.DeleteModel(
            name='Location',
        ),
        migrations.RemoveField(
            model_name='sitesettings',
            name='school_phone',
        ),
    ]
