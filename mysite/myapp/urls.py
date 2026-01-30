from django.urls import path
from myapp import views

urlpatterns = [
    path("", views.index, name="index"),
    path("items/", views.item, name="item"),
    path("<int:id>/",views.details, name="detail"),
    path("add/", views.add_item, name="add_item"),
    path("delete/<int:id>/", views.delete_item, name="delete_item"),
    path("update/<int:id>/", views.update_item, name="update_item"),
]

