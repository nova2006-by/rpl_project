from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Mahasiswa

# ==========================================
# FITUR LOGIN & LOGOUT (PRAKTIKUM 6)
# ==========================================

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            auth_login(request, user)
            return redirect('daftar_mahasiswa')
        else:
            messages.error(request, 'Username atau password salah!')
            
    return render(request, 'accounts/login.html')

@login_required(login_url='/accounts/login/')
def logout_view(request):
    auth_logout(request)
    return redirect('login')


# ==========================================
# FITUR CRUD MAHASISWA 
# ==========================================

@login_required(login_url='/accounts/login/')
def index(request):
    context = {
        'judul': 'Halo Mahasiswa',
        'deskripsi': 'Contoh halaman index menggunakan Django templates dan static files.'
    }
    return render(request, 'mahasiswa/index.html', context)

@login_required(login_url='/accounts/login/')
def daftar_mahasiswa(request):
    mahasiswas = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/daftar.html', {
        'mahasiswas': mahasiswas
    })

@login_required(login_url='/accounts/login/')
def tambah_mahasiswa(request):
    if request.method == 'POST':
        nim = request.POST.get('nim')
        nama = request.POST.get('nama')
        programstudi = request.POST.get('programstudi')
        angkatan = request.POST.get('angkatan') 

        Mahasiswa.objects.create(
            nim=nim, 
            nama=nama, 
            programstudi=programstudi, 
            angkatan=angkatan 
        )
        
        return redirect('daftar_mahasiswa')
        
    return render(request, 'mahasiswa/tambah.html')

@login_required(login_url='/accounts/login/')
def edit_mahasiswa(request, id):
    mahasiswa = get_object_or_404(Mahasiswa, id=id)
    
    if request.method == 'POST':
        mahasiswa.nim = request.POST.get('nim')
        mahasiswa.nama = request.POST.get('nama')
        mahasiswa.programstudi = request.POST.get('programstudi')
        mahasiswa.angkatan = request.POST.get('angkatan')
        
        mahasiswa.save()
        return redirect('daftar_mahasiswa')
        
    return render(request, 'mahasiswa/edit.html', {'mahasiswa': mahasiswa})

@login_required(login_url='/accounts/login/')
def hapus_mahasiswa(request, id):
    mhs = get_object_or_404(Mahasiswa, id=id)
    mhs.delete()
    return redirect('daftar_mahasiswa')