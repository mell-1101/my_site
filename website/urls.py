from django.urls import path
from website.views import *
from website.sitemaps import StaticViewSitemap
from django.contrib.sitemaps.views import sitemap
from blog.sitemaps import BlogSitemap

app_name='website'
sitemaps={
    'static':StaticViewSitemap,
    'blog':BlogSitemap
}
urlpatterns = [
    path('', index_view,name='index'),
    path('about', about_view,name='about'),
    path('contact',contact_view,name='contact'),
    path('newsletter',newsletter_view,name="newsletter"),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps},
     name='django.contrib.sitemaps.views.sitemap')
]