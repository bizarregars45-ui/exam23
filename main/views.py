from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import RegisterForm
from .models import Application, Profile

#регистрация
def register(request):
    form = RegisterForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()

        Profile.objects.create(
            user=user,
            full_name=form.cleaned_data['full_name'],
            phone=form.cleaned_data['phone']
        )

        login(request, user)
        return redirect('applications')
    return render(request, 'main/register.html', {'form': form})

#вход
def user_login(request):
    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)

        return redirect('admin_panel' if user.username == 'Admin26' and user.is_staff else 'applications')
    return render(request, 'main/login.html', {'form': form})

#личный кабинет
@login_required
def applications(request):
    apps = Application.objects.filter(user=request.user)
    return render(request, 'main/applications.html', {'apps': apps})

#создание заявки
@login_required
def create(request):
    if request.method == 'POST':
        Application.objects.create(
            user=request.user,
            place_name=request.POST['place_name'],
            start_date=request.POST['start_date'],
            payment_method=request.POST['payment_method']
        )
        return redirect('applications')
    return render(request, 'main/create.html')

#панель администратора
@login_required
@user_passes_test(lambda user: user.username == 'Admin26' and user.is_staff)
def admin_panel(request):
    apps = Application.objects.all()
    return render(request, 'main/admin.html', {'apps': apps})

#изменение статуса
@login_required
@user_passes_test(lambda user: user.username == 'Admin26' and user.is_staff)
def update_status(request, id):
    app = get_object_or_404(Application, id=id)
    statuses = ['Новая', 'Банкет назначен', 'Банкет завершен']

    if request.method == 'POST' and request.POST.get('status') in statuses:
        app.status = request.POST['status']
        app.save()

    return redirect('admin_panel')
