

# Register your models here.
from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "first_name",
        "last_name",
        "email",
        "department",
        "salary",
        "joining_date",
    )

    search_fields = (
        "first_name",
        "last_name",
        "email",
        "department",
    )

    list_filter = (
        "department",
        "joining_date",
    )

    ordering = ("id",)