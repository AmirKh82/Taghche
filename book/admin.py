from django.contrib import admin
from .models import Category ,Auther , Publisher , Narrator , Book , Translater

# Register your models here.

admin.site.register(Category)
admin.site.register(Translater)
admin.site.register(Narrator)
admin.site.register(Publisher)
admin.site.register(Book)
admin.site.register(Auther)