from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse

# Create your views here.




def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        form = AuthenticationForm(request=request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())

            messages.success(request, 'You logged in successfully!')
            return redirect('/')

        else:
            messages.error(request, 'Invalid username or password.')

    else:
        form = AuthenticationForm()

    context = {'form': form}
    return render(request, "accounts/login.html", context)


@login_required
def logout_view(request):
    if request.user.is_authenticated:

        logout(request)
    return redirect('/')




def signup_view(request):
    if  not request.user.is_authenticated:
        if request.method == "POST":
            form = UserCreationForm(request.POST)

            if form.is_valid():
                form.save()
                messages.success(request, 'Your account was created successfully!')
                return redirect('/')
            else:
                    for field, errors in form.errors.items():
                        for error in errors:
                            messages.error(request, error)

        else:
            form = UserCreationForm()

        context = {'form': form}
        return render(request, 'accounts/sign_up.html', context)
    else:
        return redirect('/')