from django.shortcuts import render,get_object_or_404 #it will try to get an object,else error404
from .models import Blog

def all_blogs(request):
    blogs=Blog.objects.order_by('-date')[:5]
    return render(request,'blog/all_blogs.html',{'blogs':blogs})

def detail(request,blog_id):
    blog = get_object_or_404(Blog,pk=blog_id) #Blog is class name and pk is primary key so it will search the database for this value
    return render(request,'blog/detail.html',{'blog' : blog} )