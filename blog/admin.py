from django.contrib import admin
from guardian.admin import GuardedModelAdmin
from .models import Post


class PostAdmin(GuardedModelAdmin):
    list_display = ('name',)


admin.site.register(Post, PostAdmin)
