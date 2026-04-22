from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

# Create your views here.
def Sum(request):
    if request.method=="POST":
        a=int(request.POST.get('txt_num1'))
        b=int(request.POST.get('txt_num2'))
        c=a+b
        return render(request,"Basics/Sum.html",{'result':c})
    else:
        return render(request,"Basics/Sum.html")
def Largest(request):
    if request.method=="POST":
        a=int(request.POST.get('txt_num1'))
        b=int(request.POST.get('txt_num2'))
        if (a>b):
            c=a
            return render(request,"Basics/Largest.html",{'result':c})
        else:
            c=b
            return render(request,"Basics/Largest.html",{'result':c})
    else:
        return render(request,"Basics/Largest.html")
def Calculator(request):
    if request.method=="POST":
        a=int(request.POST.get('txt_num1'))
        b=int(request.POST.get('txt_num2'))
        btn=request.POST.get('btn_submit')
        if btn == '+':
            c=a+b
        elif btn == '-':
            c=a-b
        elif btn == '/':
            c=a/b
        elif btn == '*':
            c=a*b
        return render(request,"Basics/Calculator.html",{'result':c})
    else:
        return render(request,"Basics/Calculator.html")