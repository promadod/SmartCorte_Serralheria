from django.contrib import admin
from django.urls import path
from app_serralheria import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),
    path('novo/', views.criar_orcamento, name='novo'),
    path('orcamento/<int:id>/', views.detalhe_orcamento, name='detalhe'),
    path('orcamento/<int:id>/pdf/', views.gerar_pdf, name='pdf_orcamento'),
]
