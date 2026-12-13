"""
URL configuration for hospital project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from patient  import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'patients', views.PatientViewSet, basename='Patient') 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/',views.index,name='index'),
    path('login/',views.userlogin,name='login'),
    path('booking/',views.booking,name='booking'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('profile/',views.profile,name='profile'),
    path('add_patient/',views.add_patient,name='add_patient'),
    path('patient/edit/<int:pk>/', views.edit_patient_view, name='edit_patient'),
    path('patient/delete/<int:pk>/', views.delete_patient_view, name='delete_patient'), 
    path('', include(router.urls)),
    path('make_payment/', views.make_payment, name='make_payment'),
]