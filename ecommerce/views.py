from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.views import View
from django.views.generic import ListView, DetailView
from django.views.generic.edit import DeleteView
from django.views.generic.base import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Store, CartItem
# Create your views here.


class HomePageView(ListView):
    template_name ="index.html"
    model = Store
    ordering = ['-id']
    context_object_name = "store_products"
    
    def get_queryset(self):
        queryset = super().get_queryset()
        data = queryset[:10]
        return data

class productPage(DetailView):
    model = Store
    template_name = 'product-page.html'
    context_object_name = 'product'
    
class ProductCart(View):
    def get(self, request):
        if not request.user.is_authenticated:
            return HttpResponse ("⚠ You must log in to view the products in your cart")
        
        cart_items = CartItem.objects.filter(user=request.user)
        total_price = sum(item.product.price * item.quantity for item in cart_items)
        
        context = {
            "cart_items":cart_items,
            "total_price": total_price,
        }
        return render(request, "cart.html", context)

class AddToCart(View):
    def post(self, request, product_id):
        if not request.user.is_authenticated:
            return HttpResponse("⚠ You must log in before adding products to your card.")
        
        product = get_object_or_404(Store, id=product_id)
        cart_item, created_at = CartItem.objects.get_or_create(product=product, user=request.user)
        cart_item.quantity +=1
        cart_item.save()
        return redirect("product-card")

class RemoveToCart(DeleteView):
    model = CartItem
    success_url = "/"
    template_name = "confirm_delete.html"
        