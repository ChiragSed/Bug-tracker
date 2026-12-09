from django.urls import path
from django.shortcuts import redirect
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from . import views

# Redirect root '/' to login page
def redirect_to_login(request):
    return redirect('login')

urlpatterns = [
    # Root redirects to login
    path('', redirect_to_login, name='home'),

    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='tickets/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
    path('logged-out/', views.logged_out, name='logged-out'),

    # Ticket URLs (all require login)
    path('tickets/', login_required(views.TicketListView.as_view()), name='ticket-list'),
    path('tickets/create/', login_required(views.TicketCreateView.as_view()), name='ticket-create'),
    path('tickets/<int:pk>/update/', login_required(views.TicketUpdateView.as_view()), name='ticket-update'),
    path('tickets/<int:pk>/delete/', login_required(views.TicketDeleteView.as_view()), name='ticket-delete'),
]
