from django.http import HttpResponse,JsonResponse,HttpResponseRedirect
from django.shortcuts import render
from website.forms import Contactform,Newsletterform
def index_view(request):
    return render (request,"website/index.html") 

def about_view(request):
    return render (request,"website/about.html")


def contact_view(request):
    if request.method=="POST":
        form=Contactform(request.POST)
        if form.is_valid():
            form.save()
    form=Contactform()
    return render (request,"website/contact.html")

def newsletter_view(request):
    if request.method=="POST":
        form=Newsletterform(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/')

    else:
        return HttpResponseRedirect('/')


