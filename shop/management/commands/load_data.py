"""Заповнює базу початковими даними: python manage.py load_data

Можна запускати кілька разів: дублікатів не буде.
"""
from django.core.management.base import BaseCommand

from shop.models import Brand, Feature, Watch


class Command(BaseCommand):
    help = "Додає початкові бренди, особливості та годинники"

    def handle(self, *args, **options):
        # ЗАМІНА: перевір і підправ описи, роки й ціни (зараз це заглушки).
        brands = {}
        for name, country, year, desc in [
            ("Casio", "Японія", 1946, "Відомий цифровими, кварцовими та ударостійкими годинниками."),
            ("Citizen", "Японія", 1918, "Піонер технології Eco-Drive, що працює від світла."),
            ("Seiko", "Японія", 1881, "Автор першого серійного кварцового годинника."),
        ]:
            brands[name], _ = Brand.objects.update_or_create(
                name=name,
                defaults={"country": country, "founded_year": year, "description": desc},
            )

        features = {}
        for name in ["Цифровий дисплей", "Ударостійкий", "Дайвер", "Хронограф", "Сонячна батарея"]:
            features[name], _ = Feature.objects.get_or_create(name=name)

        # (бренд, модель, рік, механізм, ціна, вінтаж, флагман, особливості)
        # ЗАМІНА: додай або заміни моделі на свої.
        watches = [
            ("Casio", "Casiotron", 1974, "quartz", 300, True, False, ["Цифровий дисплей"]),
            ("Casio", "G-Shock DW-5000C", 1983, "quartz", 250, True, True, ["Цифровий дисплей", "Ударостійкий"]),
            ("Casio", "F-91W", 1989, "quartz", 20, True, True, ["Цифровий дисплей"]),
            ("Citizen", "Bullhead", 1970, "automatic", 400, True, False, ["Хронограф"]),
            ("Citizen", "Promaster Diver Eco-Drive", 2015, "solar", 250, False, True, ["Дайвер", "Сонячна батарея"]),
            ("Citizen", "Eco-Drive Chronograph", 2010, "solar", 220, False, False, ["Хронограф", "Сонячна батарея"]),
            ("Seiko", "Seiko 5", 1963, "automatic", 150, True, True, []),
            ("Seiko", "Astron", 1969, "quartz", 500, True, True, []),
            ("Seiko", "6309 Diver", 1976, "automatic", 350, True, False, ["Дайвер"]),
        ]
        for brand, model, year, movement, price, vintage, flagship, feats in watches:
            watch, _ = Watch.objects.update_or_create(
                brand=brands[brand],
                model_name=model,
                defaults={
                    "release_year": year,
                    "movement": movement,
                    "price": price,
                    "is_vintage": vintage,
                    "is_flagship": flagship,
                },
            )
            watch.features.set([features[f] for f in feats])

        self.stdout.write(self.style.SUCCESS("Дані додано."))
