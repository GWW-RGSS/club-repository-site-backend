from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('student_council', '0001_initial'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='schoolannouncements',
            options={
                'verbose_name': 'Project Announcement',
                'verbose_name_plural': 'Project Announcements',
            },
        ),
    ]
