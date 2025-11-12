from django.urls import path
from .views import login, aboutus, contact

app_name = 'salesapp'

urlpatterns = [
    path('', login, name='login'),
    path('aboutus/', aboutus, name='aboutus'),
    path('contact/', contact, name='contact'),
]