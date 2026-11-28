from django.contrib import admin

from .models import Brand, Feature, Watch

admin.site.register(Brand)
admin.site.register(Feature)


@admin.register(Watch)
class WatchAdmin(admin.ModelAdmin):
    list_display = ("model_name", "brand", "release_year", "price", "is_flagship", "in_stock")
    list_filter = ("brand", "is_vintage", "is_flagship")
