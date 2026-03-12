from django.views.generic import TemplateView
from django.views.generic.edit import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import ContratForm
from pages.models import Contrat


class HomePageView(LoginRequiredMixin, CreateView):
    model = Contrat
    form_class = ContratForm
    template_name = "pages/home.html"
    success_url = "pages/about.html"

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class AboutPageView(TemplateView):
    template_name = "pages/about.html"
