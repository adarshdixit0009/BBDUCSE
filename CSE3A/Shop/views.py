from django.shortcuts import render

# Create your views here.
def index (request):
    return render(request,'index.html')
def about (request):
    return render(request,'about.html')
def contact(request):
    if request.method=="POST":
        name=request.POST.get("name")
        name=request.POST.get("name")
        name=request.POST.get("name")

        c=contact(name=name,email=email,phone=phone,msg=msg)
        c.save()
    data=contact.objects.all()    
    return render(request,'contact.html',{"data":data})