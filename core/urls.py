from django.urls import path
from . import views
from django.contrib.auth.views import LoginView, LogoutView


urlpatterns = [
    path("", views.HomeView.as_view(), name="home" ),
    path('login/', LoginView.as_view(template_name = "core/login.html"), name='login'),
    path('login/', LogoutView.as_view(), name='logout'),
    path('signup/', views.SignupView.as_view(), name='signup'),
    path('todos/', views.TodoListView.as_view(), name='todos'),
    path('create-todo/', views.CreateTodoViews.as_view(), name='create-todo'),
    path('delete/<int:pk>', views.DeleteTodoView.as_view(), name='delete'),
    path('edit-todo/<int:pk>', views.TodoUpdateView.as_view(), name='edit-todo'),
]
