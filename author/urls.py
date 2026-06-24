from django.urls import path
from .views import user_post,user_get,user_put,user_delete,get

urlpatterns = [
    path("post",user_post,name="user_post"),
    path("get",user_get,name="user_get"),
    path("put/<int:pk>/",user_put,name="user_put"),
    path("get/<int:pk>/",get,name="get"),
    path("delete/<int:pk>/",user_delete,name="user_delete")
]
