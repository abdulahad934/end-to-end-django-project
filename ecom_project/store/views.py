from django.shortcuts import render
from .models import *
from django.views.decorators.cache import cache_page
from django.core.paginator import Paginator

@cache_page(60 * 15)
def home(request):
    product_list = Product.objects.filter(is_active=True).order_by('-created_at')

    query = request.GET.get('q')
    if query:
        product_list = product_list.filter(name__icontains=query)

    paginator = Paginator(product_list, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.filter(is_active=True)
    top_brands = Brand.objects.all()[:5]

    context = {
        "page_obj": page_obj,
        "categories": categories,
        "top_brands": top_brands,
    }
    return render(request, "home.html", context)

def base(request):
    return render(request, "base.html", {})
