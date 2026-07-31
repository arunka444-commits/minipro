from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render
from miniapp.models import detailmodel
from miniproject import settings
from django.core.mail import send_mail

def home_view(request):
    return render(request, 'home.html')


def about_view(request):
    return render(request, 'home.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Logged in successfully.')
            return redirect('admin_view')
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('login_view')

    return render(request, 'login.html')


def signup_view(request):
    return render(request, 'signup.html')

def admin_view(request):
    return render(request, 'adminhome.html')

def register_view(request):
    return render(request, 'register.html')

def edit_view(request):
    return render(request, 'editpage.html')

def table_view(request):
    return render(request, 'tablepage.html')


def usercreate(request):
    if request.method == 'POST':
        firstname = request.POST['firstname']
        lastname = request.POST['lastname']
        username = request.POST['username']
        email = request.POST['email']
        passw = request.POST['password']
        confpass = request.POST['confirm_password']
        if passw == confpass:
            if User.objects.filter(username=firstname).exists():
                messages.info(request, 'This username already exists!!!!!!')
                return redirect('signup_view')
            else:
                user = User.objects.create_user(
                    username=username,
                    first_name=firstname,
                    last_name=lastname,
                    email=email,
                    password=passw,

                )
                user.save()
                print('success')

                 # Send email
                subject = "Registration Successful"
                message = f"""
                Dear {firstname},
                Your registration was successful.
                Your login details are:
                Username: {username}
                Password: {passw}
                Thank you for registering."""

                send_mail(subject,message,settings.EMAIL_HOST_USER,[email],fail_silently=False,
                )
                messages.success(request, 'Account created successfully. Check your email.')
                return redirect('login_view')




        else:
            messages.info(request, 'password doesnt match!!!')
            print('password is not matching..')
            return redirect('signup_view')
        return redirect('login_view')
    else:
        return render(request, 'signup.html')



def db(request):
    if request.method == 'POST':
        fn = request.POST.get('name')
        mail = request.POST.get('email')
        pid = request.POST.get('patientid')
        pn = request.POST.get('phonenumber')
        gen = request.POST.get('gender')
        age = request.POST.get('age')
        img=request.FILES.get('image')

        details = detailmodel(
            name=fn,
            mail=mail,
            phonenumber=pn,
            gender=gen,
            age=age,
            patientid=pid,
            image=img
        )

        details.save()

        return redirect('register_view')

    return redirect('register_view')

def table(request):
    products = detailmodel.objects.all()
    return render(request, 'tablepage.html', {'p': products})


def patientdetail_view(request, pk):
    patient = detailmodel.objects.get(id=pk)
    return render(request, 'patientdetail.html', {'patient': patient})


def edit(request, pk):
    editdetail = detailmodel.objects.get(id=pk)
    return render(request, 'editpage.html', {'pro': editdetail})

def delete(request, pk):
    deletepro = detailmodel.objects.get(id=pk)
    deletepro.delete()
    return redirect('table')

def editdetail(request, pk):
    if request.method == 'POST':

        prod = detailmodel.objects.get(id=pk)

        prod.name = request.POST.get('name')
        prod.mail = request.POST.get('email')
        prod.phonenumber = request.POST.get('phonenumber')
        prod.gender = request.POST.get('gender')
        prod.patientid = request.POST.get('patientid')
        prod.age = request.POST.get('age')
        prod.save()
        return redirect('table')

    return redirect('register_view')


def userlist(request):
    users = User.objects.all()
    return render(request, "admindetails.html", {"users": users})
    