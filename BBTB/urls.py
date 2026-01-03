
from django.contrib import admin
from django.urls import path
from monitoring.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('BBTB', ViewBB, name='bbi'),


]
