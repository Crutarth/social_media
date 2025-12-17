from django.shortcuts import render, get_object_or_404, redirect
from post.models import Post, Like, Comment
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from post.forms import PostForm, CommentForm
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin


# Create your views here.
# class FeedListView(ListView):
#     model = Post
#     queryset = Post.objects.order_by('-id')
#     template_name = "account/feed.html"
#     context_object_name = 'posts'

    # def get_queryset(self):
    #     return Post.objects.order_by('-caption')


    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     print("------------------------SSSS")
    #     print(context)
    #     return context
    
    

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = "post/post_create.html"
    success_url = reverse_lazy("feed")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    

class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'post/post_edit.html'
    success_url = reverse_lazy('feed')
    # queryset = Post.objects.filter(user=user)
    
    def get_queryset(self):
        # Post.objects.get(user=self.request.user)
        # q = Post.objects.filter(user=self.user)
        q = Post.objects.filter(user=self.request.user)
        return q
    
class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'post/post_delete.html'
    success_url = reverse_lazy('feed')

    def get_queryset(self):
        dq = Post.objects.filter(user=self.request.user)
        return dq
    
class PostLikeView(LoginRequiredMixin, View):
    def post(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        print('post mali')
        # print(post.pk)
        # like = Like.objects.create(lk='False')

        # request.post.lk = False
        # if not request.lk == False:x
        #     post.likes.add(request.user)
        # if request.lk == False:
        #     post.likes.remove(request.user)

        # print(post.post_id)
        # post.save()

        like_false, like_true = Like.objects.get_or_create(user=request.user, post=post)
        print('like thai')
        if not like_true:
            like_false.delete()
            print('like delete')
        like_count = Like.objects.filter(post=post).count()
        return redirect('feed')
        
class CommentCrearteView(LoginRequiredMixin, CreateView):
    form_class = CommentForm
    template_name = 'post/comment_create.html'
    success_url = reverse_lazy('feed')
    context_object_name = 'comments'

    # def form_valid(self, form, pk):
    def form_valid(self, form):
        # pk = self.post.pk
        # pk = self.pk
        # post = get_object_or_404(Post, pk=Post.objects.get(pk=pk))
        pk = self.kwargs['pk']
        # pk = self.object.pk
        post = get_object_or_404(Post, pk=pk)
        form.instance.user = self.request.user
        form.instance.post = post
        form.save()
        return redirect('feed')
    
    
class CommentUpdateView(LoginRequiredMixin, UpdateView):
    model = Comment
    form_class = CommentForm
    template_name = 'post/comment_edit.html'
    success_url = reverse_lazy('feed')

    def get_queryset(self):
        cuq = Comment.objects.filter(user=self.request.user)
        return cuq
    
class CommentDeleteView(LoginRequiredMixin, DeleteView):
    model = Comment
    template_name = 'post/comment_delete.html'
    success_url = reverse_lazy('feed')

    def get_queryset(self):
        cdq = Comment.objects.filter(user=self.request.user)
        return cdq
    