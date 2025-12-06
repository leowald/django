from django.shortcuts import render
from django.http import HttpResponse

# Create your views here. These are request handlers they handle the api requests
# takes a request and returns a response


def say_hello(request):
    # pull data from a db
    # send email
    x = calculate()
    y = 2
    return HttpResponse('Hello World')


def html(request):
    return render(request, 'hello.html', {'name2': 'Leora'})


def calculate():
    x = 1
    y = 2
    return x
