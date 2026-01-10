from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from allauth.account.views import LoginView, SignupView, PasswordResetView
from .models import Profile
from .forms import ProfileForm

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/profile.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        profile, created = Profile.objects.get_or_create(user=self.request.user)
        context['profile'] = profile
        context['form'] = ProfileForm(instance=profile)
        return context

@login_required
@require_POST
def update_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST, request.FILES, instance=profile)
    if form.is_valid():
        form.save()
        return JsonResponse({'success': True, 'message': 'Profile updated successfully.'})
    else:
        return JsonResponse({'success': False, 'errors': form.errors}, status=400)

class CustomLoginView(LoginView):
    def form_invalid(self, form):
        if hasattr(self.request, 'htmx') and self.request.htmx:
            original_template = self.template_name
            self.template_name = 'account/login_htmx.html'
            response = self.render_to_response(self.get_context_data(form=form))
            self.template_name = original_template
            return response
        return super().form_invalid(form)

class CustomSignupView(SignupView):
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Ensure form is unbound on GET requests to prevent premature validation
        if self.request.method == 'GET':
            context['form'] = self.get_form_class()()
        return context

    def form_invalid(self, form):
        if hasattr(self.request, 'htmx') and self.request.htmx:
            original_template = self.template_name
            self.template_name = 'account/signup_htmx.html'
            response = self.render_to_response(self.get_context_data(form=form))
            self.template_name = original_template
            return response
        return super().form_invalid(form)

class CustomPasswordResetView(PasswordResetView):
    def form_invalid(self, form):
        if hasattr(self.request, 'htmx') and self.request.htmx:
            original_template = self.template_name
            self.template_name = 'account/password_reset_htmx.html'
            response = self.render_to_response(self.get_context_data(form=form))
            self.template_name = original_template
            return response
        return super().form_invalid(form)
