from django.urls import path
from .views import my_page, home, store, about, boots

urlpatterns = [
    path( '',my_page,name = 'page'),
    path('home/',home,name = 'home'),
    path('store/',store,name = 'store'),
    path('about/',about,name = 'about'),
    path('boots/',boots,name = 'boots')
]