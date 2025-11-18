from django.shortcuts import render

def homepage_view(request):
    return render(request, 'homepage.html')

def login_view(request):
    return render(request, 'login.html')

def about_view(request):
    return render(request, 'aboutus.html')

def contact_view(request):
    return render(request, 'contact.html')
