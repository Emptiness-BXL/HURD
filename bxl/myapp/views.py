from django.shortcuts import render

# Create your views here.
def my_page(request):
    return render(request, 'index.html')

def home(request):
    return render(request, 'home.html')

def store(request):
    return render(request, 'store.html')

def about(request):
    return render(request, 'about.html')

def boots(request):
    numbers = list(range(1, 6))
    return render(request, 'boots.html', {'numbers': numbers})