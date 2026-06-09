from django.contrib import admin
from django.urls import path
from mahasiswa import views  # Pastikan views dari mahasiswa di-import
from django.views.generic import RedirectView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='daftar/')),
    
    # URL untuk Login dan Logout
    path('accounts/login/', views.login_view, name='login'),
    path('accounts/logout/', views.logout_view, name='logout'),
    
    # URL CRUD Mahasiswa kamu yang sudah ada sebelumnya
    path('mahasiswa/', views.daftar_mahasiswa, name='daftar_mahasiswa'),
    path('mahasiswa/tambah/', views.tambah_mahasiswa, name='tambah_mahasiswa'),
    path('mahasiswa/edit/<int:id>/', views.edit_mahasiswa, name='edit_mahasiswa'),
    path('mahasiswa/hapus/<int:id>/', views.hapus_mahasiswa, name='hapus_mahasiswa'),
]