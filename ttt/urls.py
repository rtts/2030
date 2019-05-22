from django.urls import path
from .views import HomepageView

urlpatterns = [
    path('', HomepageView.as_view(), name='homepage'),
    #path('<slug:slug>/', ProjectView.as_view(), name='project'),
]
