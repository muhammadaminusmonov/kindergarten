from django.shortcuts import render, get_object_or_404, redirect
from user.models import User
from .forms import UserForm
from view.decorators import admin_required
from view.refresh import refresh_ingredient_stock

@admin_required
def user(request):
    refresh_ingredient_stock()
    users = User.objects.order_by('id').filter(role__in=[1, 2])
    ctx = {
        'users': users
    }
    return render(request, 'user.html', ctx)

@admin_required
def user_add(request):
    form = UserForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('user')
    ctx = {
        'form': form
    }
    return render(request, 'user_add.html', ctx)

@admin_required
def user_edit(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    form = UserForm(request.POST or None, instance=user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('user')
    ctx = {
        'form': form
    }
    return render(request, 'user_edit.html', ctx)

@admin_required
def user_delete(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    user.delete()
    return redirect('user')