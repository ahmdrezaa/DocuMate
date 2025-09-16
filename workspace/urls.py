from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),  # root -> dashboard
    path('import-repo/', views.input_repo, name='input_repo'),
    path('export-repo/', views.export_repo, name='export_repo'),

]