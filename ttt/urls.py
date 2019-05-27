from django.urls import path
from .views import HomepageView, MapView, TempView

urlpatterns = [
    path('', TempView.as_view()),
    path('homepage/', HomepageView.as_view(), name='homepage'),
    path('bouwbord/', MapView.as_view(), name='map'),
    #path('<slug:slug>/', ProjectView.as_view(), name='project'),
]
