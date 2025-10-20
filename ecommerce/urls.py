from django.urls import path
from . import views

urlpatterns = [
    path("", views.HomePageView.as_view(), name="homePage"),
    path("product/<slug:slug>", views.productPage.as_view(), name="productpage"),
    path("card/", views.ProductCart.as_view(), name="product-card"),
    path("add/<int:product_id>", views.AddToCart.as_view(), name="add_to_cart"),
    path("remove/<int:pk>", views.RemoveToCart.as_view(), name="remove")
]


