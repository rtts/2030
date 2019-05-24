from django.views.generic import TemplateView
from .models import Project

class HomepageView(TemplateView):
    template_name = 'ttt/frameset.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        projects = Project.objects.all()
        context.update({
            'projects': projects,
        })
        return context
