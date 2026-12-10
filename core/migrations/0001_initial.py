from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Product',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='نام محصول')),
                ('category', models.CharField(max_length=100, verbose_name='دسته‌بندی')),
                ('price', models.PositiveIntegerField(verbose_name='قیمت (تومان)')),
                ('quantity', models.PositiveIntegerField(verbose_name='تعداد')),
                ('description', models.TextField(verbose_name='توصیف محصول')),
            ],
        ),
    ]
