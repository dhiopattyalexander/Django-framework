from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('fasilitas/', views.fasilitas, name='fasilitas'),
    path('katalog/ps5/', views.katalog_ps5, name='katalog_ps5'),
    path('katalog/ns2/', views.katalog_ns2, name='katalog_ns2'),
    path('booking/', views.booking, name='booking'),
    path('games/', views.games, name='games'),
    path('tentang-kami/', views.tentang_kami, name='tentang_kami'),
    path('hubungi-kami/', views.hubungi_kami, name='hubungi_kami'),
    path('process_payment/', views.process_payment, name='process_payment'),
]