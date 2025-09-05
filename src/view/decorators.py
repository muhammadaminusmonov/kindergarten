from django.shortcuts import render

def admin_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 3:
            return render(request, '403.html')
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def manager_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 1:
            return render(request, '403.html')
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def cook_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 2:
            return render(request, '403.html')
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def admin_or_manager_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role not in [1, 3]:
            return render(request, '403.html')
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def admin_or_cook_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role not in [2, 3]:
            return render(request, '403.html')
        return view_func(request, *args, **kwargs)
    return _wrapped_view

