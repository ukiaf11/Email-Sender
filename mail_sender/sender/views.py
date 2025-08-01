from django.shortcuts import render
from django.core.mail import EmailMessage
from .forms import EmailForm

def send_email(request):
    sent = False

    if request.method == 'POST':
        form = EmailForm(request.POST, request.FILES)
        if form.is_valid():
            recipient_email = form.cleaned_data.get('email')
            subject = form.cleaned_data.get('subject')
            message = form.cleaned_data.get('message')
            uploaded_file = request.FILES.get('file')

            email = EmailMessage(
                subject,
                message,
                'ukiaf11@gmail.com',  # sender
                [recipient_email],    # recipient list
            )

            if uploaded_file:
                email.attach(uploaded_file.name, uploaded_file.read(), uploaded_file.content_type)

            email.send()
            sent = True
            form = EmailForm()
    else:
        form = EmailForm()

    return render(request, 'send_email.html', {'form': form, 'sent': sent})
















