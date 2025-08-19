from django.contrib import admin

from accounts.models import CustomUser,final

# Register your models here.
admin.site.register(CustomUser)
admin.site.register(final)
