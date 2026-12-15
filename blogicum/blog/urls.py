from django.urls import path

from . import views
from .views import (
    RegistrationView,
    category_posts,
    index,
    post_detail,
    profile,
)

app_name = 'blog'


urlpatterns = [
    path('', index, name='index'),
    path(
        'posts/create/',
        views.PostCreateView.as_view(),
        name='post_create'
    ),
    path(
        'posts/<int:post_id>/',
        post_detail,
        name='post_detail'
    ),
    path(
        'posts/<int:post_id>/edit/',
        views.PostUpdateView.as_view(),
        name='post_edit'
    ),
    path(
        'posts/<int:post_id>/delete/',
        views.PostDeleteView.as_view(),
        name='post_delete'
    ),
    path(
        'posts/<int:post_id>/comment/',
        views.add_comment,
        name='add_comment'
    ),
    path(
        'posts/<int:post_id>/edit_comment/<int:comment_id>/',
        views.CommentUpdateView.as_view(),
        name='edit_comment'
    ),
    path(
        'posts/<int:post_id>/delete_comment/<int:comment_id>/',
        views.CommentDeleteView.as_view(),
        name='delete_comment'
    ),
    path(
        'category/<slug:category_slug>/',
        category_posts,
        name='category_posts'
    ),
    path(
        'auth/registration/',
        RegistrationView.as_view(),
        name='registration'
    ),
    path(
        'profile/edit/',
        views.ProfileEditView.as_view(),
        name='edit_profile'
    ),
    path(
        'profile/<str:username>/',
        profile,
        name='profile'
    ),
]
