from django.shortcuts import render, redirect
from .forms import LoginForm
from django.contrib.auth import authenticate, login as auth_login, logout
from view.refresh import refresh_ingredient_stock

def login_view(request):
    refresh_ingredient_stock()
    form = LoginForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth_login(request, user)
                return redirect('dashboard')

    ctx = {'form': form}
    return render(request, 'login.html', ctx)

def logout_view(request):
    logout(request)
    return redirect('login')