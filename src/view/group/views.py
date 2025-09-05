from django.shortcuts import render, redirect, get_object_or_404
from kids.models import Group, Kids
from .forms import GroupForm, KidForm
from view.decorators import admin_required, manager_required, cook_required, admin_or_cook_required, admin_or_manager_required
from view.refresh import refresh_ingredient_stock

def group(request):
    refresh_ingredient_stock()
    groups = Group.objects.all()
    ctx = {
        'groups': groups
    }
    return render(request, 'group.html', ctx)

@admin_or_manager_required
def group_add(request):
    form = GroupForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('group')
    ctx = {
        'form': form
    }
    return render(request, 'group_add.html', ctx)

@admin_or_manager_required
def group_detail(request, group_id):
    refresh_ingredient_stock()
    group = get_object_or_404(Group, pk=group_id)
    form = GroupForm(request.POST or None, instance=group)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('group')
    kids = Kids.objects.filter(group=group)
    ctx = {
        'form': form,
        'kids': kids,
    }
    return render(request, 'group_detail.html', ctx)


@admin_or_manager_required
def group_delete(request, group_id):
    group = get_object_or_404(Group, pk=group_id)
    group.delete()
    return redirect('group')

@admin_or_manager_required
def kid_add(request):
    form = KidForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('group')
    ctx = {
        'form': form
    }
    return render(request, 'kid_add.html', ctx)


@admin_or_manager_required
def kid_detail(request, kid_id):
    kid = get_object_or_404(Kids, pk=kid_id)
    form = KidForm(request.POST or None, instance=kid)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('group')
    ctx = {'form': form}
    return render(request, 'kid_detail.html', ctx)

@admin_or_manager_required
def kid_delete(request, kid_id):
    kid = get_object_or_404(Kids, pk=kid_id)
    kid.delete()
    return redirect('group')