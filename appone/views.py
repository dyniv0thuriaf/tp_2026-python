from django.shortcuts import render, redirect
from .forms import CompanyForm

def add_company(request):
    if request.method == "POST":
        form = CompanyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_company')
    else:
        form = CompanyForm()
    return render(request, 'appone/form.html', {'form': form})