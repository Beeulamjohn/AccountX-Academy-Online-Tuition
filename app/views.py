from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def courses(request):
    return render(request, 'course.html')

def care(request):
    return render(request, 'career.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')