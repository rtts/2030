from django.views.generic import TemplateView
from .models import Config

def get_config(parameter):
    '''Gets or creates the requested parameter.

    '''
    if parameter not in [t[0] for t in Config.TYPES]:
        raise ValueError('Invalid configuration parameter requested')
    (c, created) = Config.objects.get_or_create(parameter=parameter)
    return c.content

class HomepageView(TemplateView):
    template_name = 'ttt/homepage.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        left = get_config(10)
        right = get_config(20)
        footer = get_config(90)
        context.update({
            'left': left,
            'right': right,
            'footer': footer,
        })
        return context

class MapView(TemplateView):
    template_name = 'ttt/map.html'

class TempView(TemplateView):
    template_name = 'ttt/frameset.html'
