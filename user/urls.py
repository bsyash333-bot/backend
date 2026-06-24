from django.urls import path
from .views import user_post,user_get,create_post,put_user,delete_user,get_user
urlpatterns = [
    path("post",user_post,name="user_post"),
    path("get",user_get,name="user_get"),
    path("create_post",create_post,name="create_post"),
    path("put/<int:pk>/",put_user,name="put_user"),
    path("delete/<int:pk>/",delete_user,name="delete_user"),
    path("get_user/<int:pk>/",get_user,name="get_user")
]


