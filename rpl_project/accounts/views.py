from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages

# ==========================================
# FITUR LOGIN & LOGOUT DI APLIKASI ACCOUNTS
# ==========================================

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            auth_login(request, user)
            # Arahkan ke daftar mahasiswa setelah sukses login
            return redirect('daftar_mahasiswa')
        else:
            messages.error(request, 'Username atau password salah!')
            
    # Merender file login.html yang sudah kamu buat tadi
    return render(request, 'accounts/login.html')

def logout_view(request):
    auth_logout(request)
    return redirect('login')