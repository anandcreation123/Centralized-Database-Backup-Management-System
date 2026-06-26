from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Application
from .forms import ApplicationForm


@login_required
def application_list(request):
    apps = Application.objects.all().order_by('-created_at')
    return render(request, 'applications/application_list.html', {'apps': apps})


@login_required
def application_add(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('application_list')
    else:
        form = ApplicationForm()
    return render(request, 'applications/application_form.html', {'form': form, 'title': 'Add Application'})


@login_required
def application_edit(request, pk):
    app = get_object_or_404(Application, pk=pk)
    if request.method == 'POST':
        form = ApplicationForm(request.POST, instance=app)
        if form.is_valid():
            form.save()
            return redirect('application_list')
    else:
        form = ApplicationForm(instance=app)
    return render(request, 'applications/application_form.html', {'form': form, 'title': 'Edit Application'})


@login_required
def application_toggle_status(request, pk):
    app = get_object_or_404(Application, pk=pk)
    app.is_active = not app.is_active
    app.save()
    return redirect('application_list')