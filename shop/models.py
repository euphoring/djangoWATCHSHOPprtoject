from django.db import models


class Brand(models.Model):
    name = models.CharField("Назва", max_length=100)
    country = models.CharField("Країна", max_length=100)
    founded_year = models.IntegerField("Рік заснування")
    description = models.TextField("Опис", blank=True)

    def __str__(self):
        return self.name


class Feature(models.Model):
    name = models.CharField("Особливість", max_length=100)

    def __str__(self):
        return self.name


class Watch(models.Model):
    MOVEMENT_CHOICES = [
        ("quartz", "Кварцовий"),
        ("automatic", "Автоматичний"),
        ("solar", "Сонячна батарея (Eco-Drive)"),
    ]

    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="watches")
    model_name = models.CharField("Модель", max_length=100)
    release_year = models.IntegerField("Рік випуску")
    movement = models.CharField("Механізм", max_length=20, choices=MOVEMENT_CHOICES)
    price = models.DecimalField("Ціна, $", max_digits=8, decimal_places=2)
    is_vintage = models.BooleanField("Вінтаж", default=False)
    is_flagship = models.BooleanField("Флагман бренду", default=False)
    in_stock = models.BooleanField("В наявності", default=True)
    description = models.TextField("Опис", blank=True)
    features = models.ManyToManyField(Feature, blank=True, related_name="watches")

    def __str__(self):
        return f"{self.brand.name} {self.model_name}"
