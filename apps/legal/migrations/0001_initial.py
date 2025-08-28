from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Contract',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('client_name', models.CharField(max_length=255, verbose_name='Наименование/ФИО клиента')),
                ('client_inn', models.CharField(blank=True, max_length=32, verbose_name='ИНН')),
                ('client_email', models.EmailField(max_length=254, verbose_name='Email')),
                ('client_phone', models.CharField(blank=True, max_length=50, verbose_name='Телефон')),
                ('pdf', models.FileField(blank=True, upload_to='contracts/')),
                ('version', models.CharField(default='1.0', max_length=16)),
            ],
            options={'ordering': ['-created_at'], 'verbose_name': 'Договор', 'verbose_name_plural': 'Договоры'},
        ),
    ]
