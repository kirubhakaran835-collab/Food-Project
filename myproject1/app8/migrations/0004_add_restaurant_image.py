from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app8', '0003_menuitem_image'),
    ]

    operations = [
        migrations.AddField(
            model_name='restaurant',
            name='image',
            field=models.ImageField(blank=True, null=True, upload_to='restaurant_images/'),
        ),
    ]
