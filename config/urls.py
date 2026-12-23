from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView
from main import views

#маршруты
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/login/')),
    path('login/', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('applications/', views.applications, name='applications'),
    path('create/', views.create, name='create'),
    path('admin-panel', views.admin_panel, name='admin_panel'),
    path('update-status/<int:id>/', views.update_status, name='update_status'),
]