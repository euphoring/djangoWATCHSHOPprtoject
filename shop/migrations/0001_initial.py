import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Brand',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='Назва')),
                ('country', models.CharField(max_length=100, verbose_name='Країна')),
                ('founded_year', models.IntegerField(verbose_name='Рік заснування')),
                ('description', models.TextField(blank=True, verbose_name='Опис')),
            ],
        ),
        migrations.CreateModel(
            name='Feature',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='Особливість')),
            ],
        ),
        migrations.CreateModel(
            name='Watch',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('model_name', models.CharField(max_length=100, verbose_name='Модель')),
                ('release_year', models.IntegerField(verbose_name='Рік випуску')),
                ('movement', models.CharField(choices=[('quartz', 'Кварцовий'), ('automatic', 'Автоматичний'), ('solar', 'Сонячна батарея (Eco-Drive)')], max_length=20, verbose_name='Механізм')),
                ('price', models.DecimalField(decimal_places=2, max_digits=8, verbose_name='Ціна, $')),
                ('is_vintage', models.BooleanField(default=False, verbose_name='Вінтаж')),
                ('is_flagship', models.BooleanField(default=False, verbose_name='Флагман бренду')),
                ('in_stock', models.BooleanField(default=True, verbose_name='В наявності')),
                ('description', models.TextField(blank=True, verbose_name='Опис')),
                ('brand', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='watches', to='shop.brand')),
                ('features', models.ManyToManyField(blank=True, related_name='watches', to='shop.feature')),
            ],
        ),
    ]