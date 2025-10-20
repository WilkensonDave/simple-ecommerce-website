from django.contrib import admin

from .models import Store, CartItem
# Register your models here.

class StoreAdmin(admin.ModelAdmin):
    prepopulated_fields ={"slug": ('title', ) }
    list_filter = ("title",  "price", "created_at")
    list_display = ("title", "price", "created_at", "updated_at")
    
class CartAdmin(admin.ModelAdmin):
    list_filter = ("quantity", "product", "user")
    list_display = ("quantity", "product_name", "user")
    
    def product_name(self, obj):
        return obj.product.name
    
    product_name.short_description = "Product Name"
    
admin.site.register(Store, StoreAdmin)
admin.site.register(CartItem, CartAdmin)