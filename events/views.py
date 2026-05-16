from django.shortcuts import render
from .forms import EventRegistrationForm

def register_event(request):

    success = False

    if request.method == 'POST':
        form = EventRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            success = True
            form = EventRegistrationForm()

    else:
        form = EventRegistrationForm()

    context = {
        'form': form,
        'success': success
    }

    return render(request, 'events/register.html', context)