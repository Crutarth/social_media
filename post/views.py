from django.shortcuts import render, get_object_or_404, redirect
from post.models import Post, Like, Comment
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from post.forms import PostForm, CommentForm
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
    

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
    
    def get_queryset(self):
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
        like_false, like_true = Like.objects.get_or_create(user=request.user, post=post)
        if not like_true:
            like_false.delete()
        like_count = Like.objects.filter(post=post).count()
        return redirect('feed')
        
class CommentCrearteView(LoginRequiredMixin, CreateView):
    form_class = CommentForm
    template_name = 'post/comment_create.html'
    success_url = reverse_lazy('feed')
    context_object_name = 'comments'

    def form_valid(self, form):
        pk = self.kwargs['pk']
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
    