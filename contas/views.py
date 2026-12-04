from django.shortcuts import redirect, render

from config.dados import carregar


def login(request):
    if request.method == "POST":
        for u in carregar("usuarios"):
            if (u["usuario"], u["senha"]) == (request.POST["usuario"], request.POST["senha"]):
                request.session["usuario"] = u["usuario"]
                return redirect("inicio")
    return render(request, "login.html")


def inicio(request):
    return render(request, "base.html")
