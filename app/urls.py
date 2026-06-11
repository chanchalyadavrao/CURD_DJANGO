from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
   path("",views.index, name="index"),
   path("form/",views.form,name="form"),
   path("show/",views.show,name="show"),
   path("editpage/<int:pk>",views.editpage,name="editpage"),
   path("update/<int:pk>",views.update,name="update"),
   path("deletepage/<int:pk>",views.deletepage,name="delete"),
]
