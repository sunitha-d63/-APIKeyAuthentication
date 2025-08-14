from django.urls import path
from .views import AuthenticatedView, AdminOnlyView

app_name = 'your_app'  # optional namespace

urlpatterns = [
    path('authenticated/', AuthenticatedView.as_view(), name='authenticated'),
    path('admin-only/', AdminOnlyView.as_view(), name='admin_only'),
]
