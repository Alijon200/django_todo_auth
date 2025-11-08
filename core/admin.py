from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import UserModel, Todos
# Register your models here.

@admin.register(UserModel)
class UserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("O'zim qo'shdim", {"fields": ("bio",)}),
    )
    

@admin.register(Todos)
class TodoAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', "author"]
    