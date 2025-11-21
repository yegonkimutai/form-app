from django.shortcuts import render, redirect
from django.utils import timezone
from .forms import CustomerFormForm
from .models import UploadedImage

def submit_form(request):
    if request.method == "POST":
        form = CustomerFormForm(request.POST, request.FILES)
        if form.is_valid():
            saved_form = form.save()

            # Save multiple uploaded images
            for f in request.FILES.getlist("images"):
                UploadedImage.objects.create(form=saved_form, image=f)

            return redirect("success")

    else:
        form = CustomerFormForm()

    return render(request, "form.html", {
        "form": form,
        "now": timezone.now()
    })

def success(request):
    return render(request, "success.html")


def test_form(request):
    if request.method == "POST":
        form = CustomerFormForm(request.POST)
        if form.is_valid():
            # do nothing special – just confirm it's valid
            return render(request, "test_success.html", {"form": form})
    else:
        form = CustomerFormForm()
    return render(request, "test_form.html", {"form": form})