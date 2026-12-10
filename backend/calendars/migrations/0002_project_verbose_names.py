from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('calendars', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='calendarsettings',
            name='vendor',
            field=models.CharField(default='PROJECT', max_length=50, verbose_name='Organization'),
        ),
        migrations.AlterField(
            model_name='calendarsettings',
            name='product',
            field=models.CharField(default='Project Website', max_length=50, verbose_name='Product Name'),
        ),
    ]
