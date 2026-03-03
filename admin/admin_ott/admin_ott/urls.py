"""
URL configuration for admin_ott project.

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
from ott_app import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.admin_login,name='admin_login'),
    path('reset/',views.reset_pass,name='reset_pass'),
    path('movieslist/',views.movies_list,name='movies_list'),
    path('userlist/',views.users_list,name='users_list'),
    path('report/',views.report,name='report'),
    path('history/<int:id>',views.user_history,name='user_history'),
    path('view/<int:id>',views.movie_view,name='movie_view'),
    path('edit/<int:id>',views.edit_movie,name='edit_movie'),
    path('create/',views.create_movie,name='create_movie'),
    path('delete/<int:id>',views.delete_movie,name="delete_movie"),
    path('status/<int:id>',views.user_status,name="user_status"),
    path('logout/',views.logout_view,name="logout"),
    path('stream/<int:id>/',views.stream_movie,name = 'stream_movie'),
    
    path('api/signup',views.Signup,name='signupapi'),
    path('api/login',views.Login,name='loginapi'),
    path('api/movies_list',views.movie_list,name='movieslist_api'),
    path('api/movie_detail/<int:id>',views.movie_detail,name='moviedetail_api'),
    path('api/get_watchlist',views.get_watchlist,name = 'get_wathclist'),
    path('api/add_watchlist/<int:movie_id>',views.add_to_watchlist,name='add_watchlist'),
    path('api/delete_watchlist/<int:movie_id>',views.delete_watchlist,name='delete_watchlist'),
    path('api/add_watchhistory/<int:movie_id>',views.add_watch_history,name='add_watchhistory'),
    path('api/get_watchhistory',views.get_watch_history,name='get_watchhistory'),
    path('api/change_password',views.change_password,name='change_password'),
    path('api/logout',views.logout_user,name="logout_api"),
    path('api/delete_watchhistory/<int:movie_id>',views.delete_watchhistory,name="delete_watchhistory")
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
