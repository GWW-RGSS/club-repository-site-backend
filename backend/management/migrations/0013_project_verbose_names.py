from django.db import migrations, models
import colorfield.fields
import osm_field.fields
import phonenumber_field.modelfields
import management.models


class Migration(migrations.Migration):

    dependencies = [
        ('management', '0012_pagesettings_verbose_tab_name'),
    ]

    operations = [
        migrations.AlterField(
            model_name='location',
            name='location',
            field=osm_field.fields.OSMField(help_text='Click on the map to set the location. You can also search for it in the search bar.', lat_field='location_lat', lon_field='location_lon', null=True, verbose_name='Location'),
        ),
        migrations.AlterField(
            model_name='location',
            name='location_lat',
            field=osm_field.fields.LatitudeField(null=True, verbose_name='Latitude'),
        ),
        migrations.AlterField(
            model_name='location',
            name='location_lon',
            field=osm_field.fields.LongitudeField(null=True, verbose_name='Longitude'),
        ),
        migrations.AlterField(
            model_name='sitesettings',
            name='school_name',
            field=models.CharField(default='PROJECT', help_text='The name of the project or organization.', max_length=40, verbose_name='Project Name'),
        ),
        migrations.AlterField(
            model_name='sitesettings',
            name='school_email',
            field=models.EmailField(max_length=50, null=True, verbose_name='Project Email'),
        ),
        migrations.AlterField(
            model_name='sitesettings',
            name='school_phone',
            field=phonenumber_field.modelfields.PhoneNumberField(help_text='The phone number should include the area code (+1), followed by the digits with no spaces or non-numerial characters.', max_length=128, null=True, region=None, verbose_name='Project Phone'),
        ),
        migrations.AlterField(
            model_name='sitesettings',
            name='site_logo',
            field=models.ImageField(help_text='This is the icon that represents your project. This image will be displayed on the navigation bar and the homepage.', upload_to=management.models.SiteLogoRename),
        ),
        migrations.AlterField(
            model_name='sitesettings',
            name='school_mascot',
            field=models.CharField(help_text='The mascot or symbol used by the project. (e.g., Wildcat, Rattler) *Non-plural*.', max_length=50, null=True, verbose_name='Mascot'),
        ),
        migrations.AlterField(
            model_name='sitesettings',
            name='school_primary_color',
            field=colorfield.fields.ColorField(default='#000000', help_text='This is the primary color of the project. It should be a hex code (e.g., #FF0000).', image_field=None, max_length=25, samples=None, verbose_name='Primary Color'),
        ),
        migrations.AlterField(
            model_name='sitesettings',
            name='school_secondary_color',
            field=colorfield.fields.ColorField(default='#FFFFFF', help_text='This is the secondary color of the project. It should be a hex code (e.g., #000000).', image_field=None, max_length=25, samples=None, verbose_name='Secondary Color'),
        ),
        migrations.AlterField(
            model_name='sitesettings',
            name='school_tertiary_color',
            field=colorfield.fields.ColorField(default='#FF0000', help_text="This is the 'accent' color of the site. It should be a hex code (e.g., #FFFFFF).", image_field=None, max_length=25, samples=None, verbose_name='Tertiary / Accent Color'),
        ),
        migrations.AlterField(
            model_name='sitesettings',
            name='school_domain',
            field=models.CharField(help_text="This is the project's email domain. e.g. example.com. This is used for email verification", max_length=50, null=True, verbose_name='Project Domain'),
        ),
    ]
