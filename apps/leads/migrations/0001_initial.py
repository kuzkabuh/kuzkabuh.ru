from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Lead',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('name', models.CharField(max_length=120, verbose_name='Имя')),
                ('phone', models.CharField(blank=True, max_length=50, verbose_name='Телефон')),
                ('email', models.EmailField(blank=True, max_length=254, verbose_name='Email')),
                ('message', models.TextField(blank=True, verbose_name='Сообщение')),
                ('source_page', models.CharField(blank=True, max_length=255, verbose_name='Страница')),
                ('utm', models.CharField(blank=True, max_length=255, verbose_name='UTM')),
                ('consent', models.BooleanField(default=False, verbose_name='Согласие с ПДн')),
                ('consent_at', models.DateTimeField(blank=True, null=True, verbose_name='Дата согласия')),
                ('consent_ip', models.GenericIPAddressField(blank=True, null=True, verbose_name='IP')),
                ('consent_ua', models.TextField(blank=True, verbose_name='User-Agent')),
            ],
            options={'ordering': ['-created_at'], 'verbose_name': 'Лид', 'verbose_name_plural': 'Лиды'},
        ),
    ]
