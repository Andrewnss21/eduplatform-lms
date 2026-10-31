from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm

def home_view(request):
    return render(request, 'accounts/home.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'¡Cuenta creada exitosamente para {username}! Inicia sesión.')
            return redirect('login')
    else:
        form = UserRegisterForm()

    return render(request, 'accounts/register.html', {'form': form})

@login_required
def dashboard_view(request):
    user = request.user
    user_groups = user.groups.values_list('name', flat=True)

    is_admin = user.is_superuser or 'Administrador' in user_groups
    is_gestor = 'Gestor' in user_groups
    is_usuario = 'Usuario' in user_groups or (not is_admin and not is_gestor)

    context = {
        'is_admin': is_admin,
        'is_gestor': is_gestor,
        'is_usuario': is_usuario,
    }
    return render(request, 'accounts/dashboard.html', context)