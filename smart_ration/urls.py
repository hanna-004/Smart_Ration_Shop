"""
URL configuration for smart_ration project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from .views import home,login_view ,logout_view, citizen_dashboard, shop_dashboard,shops_list, update_stock, submit_complaint, track_complaints, shop_complaints 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('login/', login_view,name='login'),
    path('logout/', logout_view,name='logout'),
    path('citizen/', citizen_dashboard, name='citizen_dashboard'),
    path('shop/', shop_dashboard, name='shop_dashboard'),
    path('shops/', shops_list, name='shops_list'),
    path('shop/update-stock/', update_stock, name='update_stock'),
    path('complaint/submit/', submit_complaint, name='submit_complaint'),
    path('complaints/my/', track_complaints, name='track_complaints'),
    path('shop/complaints/', shop_complaints, name='shop_complaints'),
    path("ration/", include("ration.urls")),
    path('transactions/', include('transactions.urls')),
    path("ai/", include("ai_engine.urls")),
    path('shops/', include('shops.urls')),











]


from django.conf import settings
from django.conf.urls.static import static

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
