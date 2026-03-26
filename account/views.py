from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


# Create your views here.
def register_view(request):

    if request.method == 'POST':
        user_form = UserCreationForm(request.POST)

        if user_form.is_valid():
            user_form.save()
            messages.success(request, 'Cadastro realizado com sucesso')
            return redirect('login')
        
        else:
            messages.error(request, 'Erro no cadastro, verifique os dados e tente novamente.')
    else:

        user_form = UserCreationForm()

    contexto = {
        'user_form': user_form
    }

    return render(request, 'register_user.html', context=contexto )

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('courses_list')
        else:
            messages.error(request, 'Email ou senha incorretos.')
            login_form = AuthenticationForm()
    else:
        login_form = AuthenticationForm()
    
    context = {
        'user_form': login_form
    }
    return render(request, 'login.html', context=context)


def logout_view(request):
    logout(request)
    return redirect('login')