from django.urls import path
from . import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('accounts/signup/', views.SignUpView.as_view(), name='signup'),
    path('accounts/login/', views.CustomLoginView.as_view(), name='login'),
    path('accounts/logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('join/', views.JoinView.as_view(), name='join'),
    path('donate/', views.DonateView.as_view(), name='donate'),
    path('programs/', views.ProgramsView.as_view(), name='programs'),
    path('impact/', views.ImpactView.as_view(), name='impact'),
    path('spotlight/', views.SpotlightView.as_view(), name='spotlight'),
    path('opportunities/', views.OpportunitiesView.as_view(), name='opportunities'),
    path('projects/', views.ProjectsView.as_view(), name='projects'),
    path('blog/', views.BlogView.as_view(), name='blog'),
    path('contact/', views.contact_view, name='contact'),
    
   
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

