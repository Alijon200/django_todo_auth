from django.shortcuts import render
from django.views.generic import TemplateView, FormView, ListView, DeleteView, UpdateView
from .forms import SignupForm, TodoForm
from django.urls import reverse_lazy
from django.contrib.auth import authenticate, login
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Todos
# Create your views here.

class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'core/index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["user"] = self.request.user
        return context
    


class SignupView(FormView):
    form_class = SignupForm
    template_name = 'core/signup.html'
    success_url = reverse_lazy('todos')


    def form_valid(self, form):
        user = form.save()
        username = form.cleaned_data['username']
        password = form.cleaned_data['password2']
        user = authenticate(self.request, username=username, password=password)
        if user:
            login(self.request, user)
        return super().form_valid(form)
    

class CreateTodoViews(FormView):
    form_class = TodoForm
    template_name = 'core/create-todo.html'
    success_url = reverse_lazy("todos")

    def form_valid(self, form):
        title = form.cleaned_data['title']
        description = form.cleaned_data['description']
        Todos.objects.create(title=title, description=description, author=self.request.user)
        return super().form_valid(form)
    

class TodoListView(ListView):
    template_name = 'core/todos.html'
    model = Todos
    context_object_name = 'todos'

    def get_queryset(self):
        return Todos.objects.filter(author=self.request.user)


class DeleteTodoView(DeleteView):
    model = Todos
    success_url = reverse_lazy("todos")



class TodoUpdateView(UpdateView):
    model = Todos
    form_class = TodoForm
    template_name = 'core/edit-todo.html'
    success_url = reverse_lazy('todos')
    

    