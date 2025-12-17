from django.urls import path
from post.views import PostCreateView, PostUpdateView, PostDeleteView, PostLikeView, CommentCrearteView, CommentUpdateView, CommentDeleteView

app_name = 'post'

urlpatterns = [
    path('create/', PostCreateView.as_view(), name='post_create'),
    # path('feed/', FeedListView.as_view(), name='feed'),
    path('<int:pk>/edit/', PostUpdateView.as_view(), name='post_update'),
    path('<int:pk>/delete/', PostDeleteView.as_view(), name='post_delete'),
    path('<int:pk>/like/', PostLikeView.as_view(), name='post_like'),
    path('<int:pk>/create/', CommentCrearteView.as_view(), name='comment_create'),
    path('cmt/<int:pk>/edit/', CommentUpdateView.as_view(), name='comment_update'),
    path('cmt/<int:pk>/delete/', CommentDeleteView.as_view(), name='comment_delete'),
]
