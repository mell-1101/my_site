from django import template
from blog.models import Post
from blog.models import Category
from django.utils import timezone

register = template.Library()

@register.simple_tag(name='total_post')
def enum():
    posts=Post.objects.filter(status=1)
    return posts


@register.inclusion_tag('blog/blog-popular-post.html')
def latestposts(arg=4):
    posts=Post.objects.filter(status=1).order_by('published_date')[:arg]
    return{'posts':posts}


@register.inclusion_tag('blog/blog-post-categories.html')
def postcategories():
    posts=Post.objects.filter(status=1)
    categories=Category.objects.all()
    cat_dict={}
    for name in categories:
        cat_dict[name]=posts.filter(category=name).count()
    return{'categories':cat_dict}


@register.inclusion_tag('blog/blog-last-posts.html')
def last_posts():
    posts=Post.objects.filter(status=1,published_date__lte=timezone.now()).order_by('-published_date')[:6]
    return{'posts':posts}