"""
URL configuration for landlord_portal project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from rentals_app import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('rentals/', views.rentals, name='rentals'),
    path('add_rental/', views.add_rental, name='add_rental'),
    path('<int:rental_id>/edit_rental/', views.edit_rental, name='edit_rental'),
    path('<int:rental_id>/delete_rental/', views.delete_rental, name='delete_rental'),
    path('applications/', views.applications_view, name='applications'),
    path('<int:application_id>/view_application/', views.view_application, name='view_application'),
    path('<int:application_id>/update_application_status/', views.update_application_status, name='update_application_status'),
    path('<int:application_id>/undo_approval/', views.undo_approval, name='undo_approval'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)