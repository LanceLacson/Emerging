from django.http import HttpResponse

def page1(request):
    return HttpResponse("Welcome to Page 1!")
