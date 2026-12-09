from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth import login
from .models import Ticket
from .forms import TicketForm, UserRegisterForm

# ---------------------------
# User Registration
# ---------------------------
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            login(request, user)  # Auto login after registration
            return redirect('ticket-list')
    else:
        form = UserRegisterForm()
    return render(request, 'tickets/register.html', {'form': form})

# ---------------------------
# READ - List all tickets
# ---------------------------
class TicketListView(ListView):
    model = Ticket
    template_name = 'tickets/ticket_list.html'
    context_object_name = 'tickets'

# ---------------------------
# CREATE - Report new bug
# ---------------------------
class TicketCreateView(LoginRequiredMixin, CreateView):
    model = Ticket
    form_class = TicketForm
    template_name = 'tickets/ticket_create.html'
    success_url = reverse_lazy('ticket-list')
    
    # Automatically set the creator
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        messages.success(self.request, 'Bug reported successfully!')
        return super().form_valid(form)

# ---------------------------
# UPDATE - Edit ticket (status editable only by staff)
# ---------------------------
class TicketUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Ticket
    form_class = TicketForm
    template_name = 'tickets/ticket_update.html'
    success_url = reverse_lazy('ticket-list')
    
    # Allow only ticket owner or staff to access the form
    def test_func(self):
        ticket = self.get_object()
        return self.request.user == ticket.created_by or self.request.user.is_staff

    # Disable 'status' field for non-admins
    def get_form(self, *args, **kwargs):
        form = super().get_form(*args, **kwargs)
        if not self.request.user.is_staff:
            if 'status' in form.fields:
                form.fields['status'].disabled = True
        return form

    def form_valid(self, form):
        messages.success(self.request, 'Ticket updated successfully!')
        return super().form_valid(form)

# ---------------------------
# DELETE - Remove ticket
# ---------------------------
class TicketDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Ticket
    template_name = 'tickets/ticket_confirm_delete.html'
    success_url = reverse_lazy('ticket-list')
    
    # Check if current user is the owner
    def test_func(self):
        ticket = self.get_object()
        return self.request.user == ticket.created_by
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Ticket deleted successfully!')
        return super().delete(request, *args, **kwargs)

# ---------------------------
# LOGOUT PAGE
# ---------------------------
def logged_out(request):
    return render(request, 'tickets/logout.html')
