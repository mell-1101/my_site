from django.shortcuts import render, get_object_or_404, get_list_or_404
from blog.models import Post,Comment
from django.utils import timezone 
from django.core.paginator import Paginator,PageNotAnInteger,EmptyPage
from blog.forms import CommentForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# Create your views here.

@login_required
def blog_home(request, **kwargs, ):
    posts = Post.objects.filter(
        status=True, published_date__lte=timezone.now())
    if kwargs.get('cat_name') != None:
        posts = posts.filter(category__name=kwargs['cat_name'])
    if kwargs.get('author_username') != None:
        posts = posts.filter(author__username=kwargs['author_username'])
    if kwargs.get('tag_name') != None:
        posts = posts.filter(tags__name__in=[kwargs['tag_name']])
    posts=Paginator(posts,3)
    try:
    
        page_number=request.GET.get('page')
        posts=posts.get_page(page_number)   
    except PageNotAnInteger:
        posts=posts.get_page(1)
    except EmptyPage:
        posts=posts.get_page(1)

    context = {'posts': posts}
    return render(request, 'blog/blog-home.html', context)
    


def blog_single(request, pid):
    published_posts = Post.objects.filter(
        status=True,
        published_date__lte=timezone.now()
    ).order_by('id')

    post = get_object_or_404(published_posts, id=pid)

    if request.method == "POST":
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
            messages.add_message(request, messages.SUCCESS, 'your comment was submited successfully !')
        else:
            messages.add_message(request, messages.ERROR, 'your comment was not submited , try again')

    post.counted_views += 1
    post.save()

    posts = list(published_posts)
    index = posts.index(post)

    previous_post = posts[index - 1] if index > 0 else None
    next_post = posts[index + 1] if index < len(posts) - 1 else None
    comments = Comment.objects.filter(post=post.id, approved=True).order_by('-created_date')
    form = CommentForm()

    context = {
        'post': post,
        'previous_post': previous_post,
        'next_post': next_post,
        'comments': comments,
        'form': form
    }

    return render(request, 'blog/blog-single.html', context)


def blog_category(request, cat_name):
    posts = Post.objects.filter(status=1)
    posts = posts.filter(category__name=cat_name)
    context = {'post': posts}
    return render(request, 'blog/blog-home.html', context)

def blog_search(request):
    posts = Post.objects.filter(status=1)
    if request.method=='GET':
        posts=posts.filter(content__contains=request.GET.get('s')) | posts.filter(title__contains=request.GET.get('s'))
        


    context = {'posts': posts}
    return render(request, 'blog/blog-home.html', context)

