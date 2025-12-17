from django.contrib import admin
from post.models import Post, Like, Comment

# Register your models here.
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'image', 'caption', 'created_at']
    list_filter = ("created_at",)
admin.site.register(Post, PostAdmin)

class LikeAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'post', 'lk',]
admin.site.register(Like, LikeAdmin)

class CommentAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'post', 'cmmt',]
admin.site.register(Comment, CommentAdmin)