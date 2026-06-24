from django.urls import path
from.views import user_post,user_get,user_delete,user_put,get_book,get_author,get_published,get_price,get_range,get_title
urlpatterns = [
    path("post",user_post,name='user_post'),
    path("get",user_get,name='user_get'),
    path("put/<int:pk>/",user_put,name='user_put'),
    path("delete/<int:pk>/",user_delete,name='user_delete'),
    path("get_book/<int:pk>/",get_book,name='get_book'),
    path("fetch/",get_author,name='get_author'),
    path("published/",get_published,name='get_published'),
    path("price/",get_price,name='get_price'),
    path("range/",get_range,name='get_range'),
    path("title/",get_title,name='get_title')
]
