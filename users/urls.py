from django.urls import path
from .views import RegisterView, LoginView, ProfileView,TestAPI
from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework_simplejwt.views import TokenBlacklistView
# from .views import add_user
# from .views import add_user, get_users
# from .views import add_user, get_users, delete_user
# from .views import add_user, get_users, delete_user, update_user



urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('profile/', ProfileView.as_view()),
    path('test/', TestAPI.as_view()),
    # path('refresh/', TokenRefreshView.as_view()), 
    # path('logout/', TokenBlacklistView.as_view()),
    # path('all-users/', AllUsersView.as_view()),
    # path("add-user/", add_user),
    # path("users/", get_users),
    # path("delete-user/<str:user_id>/", delete_user),
    # path("update-user/<str:user_id>/", update_user),
]
