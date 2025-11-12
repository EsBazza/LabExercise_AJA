from django.shortcuts import render

def aboutus(request):
    return render(request, 'salesapp/aboutus.html')

def contact(request):
    return render(request, 'salesapp/contact.html')

def login(request):
    return render(request, 'salesapp/login.html')