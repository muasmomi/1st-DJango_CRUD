#urls file here was create specifically for the blog app, and it will be included in the main urls.py file of the project (myapp/urls.py) to route requests to the blog views.
from django.urls import path
from . import views # Import the views from the current app (blog)

urlpatterns = [             # Define the URL patterns for the blog app (building the URL patterns for the blog app)
    path("", views.home, name="home"), # Define a URL pattern for the home view
    path("post/<int:pk>/", views.post_details, name="post-detail"), # Define a URL pattern for the post detail view, where <int:pk> captures the primary key of the post
    path("post/new/", views.PostCreateView.as_view(), name="post-create"), # Define a URL pattern for the post creation view
    path("post/<int:pk>/edit/", views.PostUpdateView.as_view(), name="post-update"), # Define a URL pattern for the post update view, where <int:pk> captures the primary key of the post to be updated
    path("post/<int:pk>/delete/", views.PostDeleteView.as_view(), name="post-delete"), # Define a URL pattern for the post deletion view, where <int:pk> captures the primary key of the post to be deleted
]