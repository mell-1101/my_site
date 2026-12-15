from django.http import HttpResponse,JsonResponse,HttpResponseRedirect
from django.shortcuts import render
from website.forms import Contactform,Newsletterform
from django.contrib import messages
def index_view(request):
    return render (request,"website/index.html") 

def about_view(request):
    return render (request,"website/about.html")


def contact_view(request):
    if request.method=="POST":
        form=Contactform(request.POST)
        if form.is_valid():
            contact=form.save(commit=False)
            contact.name='anonymous'
            contact.save()
            messages.add_message(request,messages.SUCCESS,'your ticket was sumbited successfully !')
        else:
            messages.add_message(request,messages.ERROR,'your ticket was not sumbited , try again')


    form=Contactform()
    return render (request,"website/contact.html",{'form':form})
        
    

def newsletter_view(request):
    if request.method=="POST":
        form=Newsletterform(request.POST)
        if form.is_valid():
            form.save()

            return HttpResponseRedirect('/')

    else:
        return HttpResponseRedirect('/')


