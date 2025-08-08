from django.shortcuts import render


from .form import Imageform
from .models import Image

def index(request):
    if request.method == "POST":
        form=Imageform(data=request.POST,files=request.FILES)
        if form.is_valid():
            form.save()
            obj=form.instance
            return render(request,"index.html",{"obj":obj})
        else:
            form=Imageform()
        image=Image.objects.all()    
        return render(request,"index.html",{"img":image,"form":form})
    return render(request,"index.html")

    