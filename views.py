from django.http.response import HttpResponse
from django.shortcuts import render, redirect

# Create your views here.
# LOGIN -------------------------------------------------------------------------------------------------------
def login(request):
    print('\n---LOGIN---')
    login_fail = False  # Initialize login_fail with default value
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        access_token = get_access_token(username, password)
        print('username: ', username, '\npassword: ', password, '\naccess_token: ', access_token)
        if access_token == None:
            print('login: fail')
            login_fail = True
            return render(request, 'app_general/login.html', {'login_fail': login_fail})
        else:
            print('login: pass')
            return redirect('home', access_token)
    return render(request, 'app_general/login.html')


def get_access_token(username, password):
    if username == "admin" and password == "1234":
        access_token = "test_access_token"
        return access_token


# HOME --------------------------------------------------------------------------------------------------------
def home(request, access_token):
    context = {'user_name': "Administrator",
               'access_token': access_token
               }
    return render(request, 'app_general/home.html', context)