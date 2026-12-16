from django.contrib import admin
from blog.models import Post,Category
from django_summernote.admin import SummernoteModelAdmin
from blog.models import Comment

# Register your models here


class Postadmin(SummernoteModelAdmin):
    date_hierarchy='created_date'
    empty_value_display='-empty-'
    fields=('title','content','status','author','image','category','published_date','tags')
    list_display=('title','counted_views','status','published_date','author')
    list_filter=('published_date','author')
    ordering_date=['created_date']
    search_fields=['title','content']
    summernote_fields = ('content',)

class ContactAdmin(admin.ModelAdmin):
    pass
class CommentAdmin(admin.ModelAdmin):
    date_hierarchy='created_date'
    empty_value_display='-empty-'
    list_display=('name','post','created_date','approved')
    list_filter=('post','approved')
    search_fields=['name','post']

admin.site.register(Comment,CommentAdmin)
admin.site.register(Post,Postadmin)
admin.site.register(Category)





