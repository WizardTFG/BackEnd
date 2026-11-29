from django.urls import path
from api.views import google_login, current_user, change_username, delete_account
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('google/', google_login),
    path('me/', current_user),
    path('change-username/', change_username),
    path('delete-account/', delete_account),
    path('token/refresh/', TokenRefreshView.as_view()),
]