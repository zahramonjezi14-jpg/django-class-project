from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name='نام محصول')
    category = models.CharField(max_length=100, verbose_name='دسته‌بندی')
    price = models.PositiveIntegerField(verbose_name='قیمت (تومان)')
    quantity = models.PositiveIntegerField(verbose_name='تعداد')
    description = models.TextField(verbose_name='توصیف محصول')

    def __str__(self):
        return self.name
