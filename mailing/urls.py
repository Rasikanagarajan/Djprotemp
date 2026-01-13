from django.urls import path
from . import views

urlpatterns = [
    # path('', views.login_view, name="index"),
    path('', views.index, name="index"),
    path('login/', views.login_view, name="login"),
    path('forgot/', views.forgot_view, name="forgot"),
    path('for_list/', views.for_list, name="for_list"),

]
