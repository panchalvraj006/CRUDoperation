from django.shortcuts import render, redirect
from .models import Contact
from django.core.exceptions import ObjectDoesNotExist
from django.http import HttpResponseNotFound


# Home page - list all contacts
def home(request):
    contacts = Contact.objects.all()
    return render(request, 'contacts/home.html', {'contacts': contacts})

# Create new contact
def newcontact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')

        Contact.objects.create(name=name, phone=phone, email=email)
        return redirect('contacts:home')
    return render(request, 'contacts/newcontact.html')

# Edit contact
def editform(request, contact_id):
    contact = Contact.objects.get(id=contact_id)
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        try:
            obj = Contact.objects.get(id=contact_id)
            obj.name = name
            obj.phone = phone
            obj.email = email
            obj.save()
        except ObjectDoesNotExist:
            return HttpResponseNotFound("No contact found.")
            
        return redirect('contacts:home')
    return render(request, 'contacts/editform.html', {'contact': contact})

#delete Contact

def deletecontact(request, contact_id):
    contact = Contact.objects.get(id=contact_id)
    if request.method == 'POST':
        contact.name = request.POST.get('name')
        contact.phone = request.POST.get('phone')
        contact.email = request.POST.get('email')

        contact.delete()    
        return redirect('contacts:home')
    return render(request, 'contacts/deletecontact.html', {'contact': contact})

def callcontact(request, contact_id):
    contact = Contact.objects.get(id=contact_id)
    
    message = f"Calling {contact.name} @ {contact.phone}....."

    return render(request, 'contacts/callcontact.html', {'message': message})