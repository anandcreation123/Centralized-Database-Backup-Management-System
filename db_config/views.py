from django.shortcuts import render, redirect
from .forms import DatabaseConfigForm
from .models import DatabaseConfig


def config_list(request):
    configs = DatabaseConfig.objects.all()
    return render(request,
                  'db_config/config_list.html',
                  {'configs': configs})


def config_add(request):

    if request.method == 'POST':

        form = DatabaseConfigForm(request.POST)

        if form.is_valid():

            obj = form.save(commit=False)

            obj.set_password(
                form.cleaned_data['password']
            )

            obj.save()

            return redirect('config_list')

    else:

        form = DatabaseConfigForm()

    return render(
        request,
        'db_config/config_form.html',
        {'form': form}
    )