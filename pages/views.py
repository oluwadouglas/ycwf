from django.shortcuts import render
from django.views.generic import TemplateView, FormView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView
from django.core.mail import mail_admins
from django.contrib import messages
from django.shortcuts import redirect
from .forms import ContactForm
from .models import ContactMessage  

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your message has been sent.")
            return redirect('contact')  # Redirect to the same page after success
    else:
        form = ContactForm()
    return render(request, 'pages/contact.html', {'form': form})


class HomeView(TemplateView):
    template_name = 'home.html'

class AboutView(TemplateView):
    template_name = 'about.html'

class SignUpView(FormView):
    template_name = 'registration/signup.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)

class JoinView(TemplateView):
    template_name = 'join.html'

class DonateView(TemplateView):
    template_name = 'donate.html'

class ProgramsView(TemplateView):
    template_name = 'programs.html'

class ImpactView(TemplateView):
    template_name = 'impact.html'

class SpotlightView(TemplateView):
    template_name = 'spotlight.html'

class OpportunitiesView(TemplateView):
    template_name = 'opportunities.html'

class ProjectsView(TemplateView):
    template_name = 'projects.html'

class BlogView(TemplateView):
    template_name = 'blog.html'

class ContactView(TemplateView):
    template_name = 'contact.html'

class CustomLoginView(LoginView):
    template_name = 'registration/login.html'
    redirect_authenticated_user = True

class CustomLogoutView(LogoutView):
    next_page = 'home'



