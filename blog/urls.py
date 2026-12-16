from django.urls import path
from blog.views import *
from blog.feeds import LatestEntriesFeed

app_name = 'blog'
urlpatterns = [
    path('', blog_home, name='blog'),
    path('<int:pid>/', blog_single, name='single'),
    path('category/<str:cat_name>/', blog_home, name='category'),
    path('tags/<str:tag_name>/', blog_home, name='tag'),
    path('rss/feed/', LatestEntriesFeed()),
    path('author/<str:author_username>', blog_home, name='author'),
    path('search/', blog_search,name='search'),
    # path('post-<int:pid>/', test, name='test')
]
