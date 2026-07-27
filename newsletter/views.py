from django.contrib import messages
from django.shortcuts import redirect
from django.views.decorators.http import require_POST
from .forms import NewsletterForm
from .models import NewsletterSubscriber


@require_POST
def subscribe(request):
    form = NewsletterForm(request.POST)
    next_url = request.POST.get('next', '/')
    if form.is_valid():
        email = form.cleaned_data['email']
        sub, created = NewsletterSubscriber.objects.get_or_create(email=email)
        if created:
            messages.success(request, "You're in! Check your inbox for a welcome email.")
        else:
            messages.info(request, "You're already subscribed — thanks for sticking around.")
    else:
        messages.error(request, 'Please enter a valid email address.')
    return redirect(next_url)
