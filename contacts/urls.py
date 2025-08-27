from django.urls import path
from . import views

app_name = "contacts"

urlpatterns = [
    path('', views.home, name='home'),              # Home page
    path('new/', views.newcontact, name='newcontact'),  # Create new contact
    path('edit/<int:contact_id>', views.editform, name='editform'), #Edit Contact
    path('delete/<int:contact_id>', views.deletecontact, name='deletecontact'),
    path('call/<int:contact_id>', views.callcontact, name='callcontact')
]
