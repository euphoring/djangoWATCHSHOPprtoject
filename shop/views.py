from django.shortcuts import get_object_or_404, render

from .models import Brand, Watch


def watch_list(request):
    watches = Watch.objects.select_related("brand").prefetch_related("features")
    return render(request, "watch_list.html", {"watches": watches})


def brand_list(request):
    brands = Brand.objects.prefetch_related("watches")
    return render(request, "brand_list.html", {"brands": brands})


def watch_detail(request, pk):
    watch = get_object_or_404(Watch, pk=pk)
    return render(request, "watch_detail.html", {"watch": watch})
