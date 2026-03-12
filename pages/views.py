from django.urls import reverse_lazy
from django.views.generic import TemplateView
from django.views.generic.edit import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import ContratForm
from pages.models import Contrat


class HomePageView(LoginRequiredMixin, CreateView):
    model = Contrat
    form_class = ContratForm
    template_name = "pages/home.html"
    success_url = reverse_lazy("about")

    def form_valid(self, form):
        form.instance.assureur = self.request.user
        return super().form_valid(form)


class AboutPageView(TemplateView):
    template_name = "pages/about.html"
