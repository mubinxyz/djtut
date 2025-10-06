from django.shortcuts import redirect
from django.contrib import messages

def teacher_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.role in ['teacher', 'admin']:
            return view_func(request, *args, **kwargs)
        messages.error(request, "You don’t have permission to access this page.")
        return redirect('home')
    return wrapper
