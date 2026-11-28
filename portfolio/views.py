from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Project, ContactMessage

def home(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message_text = request.POST.get('message')

        if name and email and message_text:
            ContactMessage.objects.create(
                name=name,
                email=email,
                message=message_text
            )
            messages.success(request, 'Terima kasih! Pesanmu sudah terkirim.')
            return redirect('/#footer')

    projects = Project.objects.all().order_by('-created_at')
    return render(request, 'portfolio/index.html', {'projects': projects})