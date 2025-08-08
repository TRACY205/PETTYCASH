from django.urls import path
from . import views

urlpatterns = [
    path('', views.view_expenses, name='view_expenses'),         # Home
    path('upload/', views.upload_expense, name='upload_expense'),  # Upload page
    path('approve/<int:expense_id>/', views.approve_expense, name='approve_expense'),
    path('reject/<int:expense_id>/', views.reject_expense, name='reject_expense'),
]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # 👈 Root URL for home
    path('upload/', views.upload_expense, name='upload_expense'),
    path('expenses/', views.view_expenses, name='view_expenses'),
]














