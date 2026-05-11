from django.shortcuts import render, get_object_or_404
from .models import Post #import the Post model from the current app's models.py file
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy

# Create your views here.
def home(request):
    posts = Post.objects.all() # Retrieve all Post objects from the database
    return render(request, "blog/home.html", {"posts": posts}) # Render the home.html template and pass the retrieved posts as context to the template

# View details
def post_details(request, pk):
    post = get_object_or_404(Post, pk=pk) # Retrieve the Post object with the given primary key (pk) or return a 404 error if it does not exist
    return render(request, "blog/post_detail.html", {"post": post}) # Render the post_detail.html template and pass the retrieved post as context to the template

# New Post
class PostCreateView(CreateView):
    model = Post # Specify the model to use for creating a new post
    template_name = "blog/post_form.html" # Specify the template to use for rendering the form
    fields = ["title", "content"] # Specify the fields to include in the form
    success_url = reverse_lazy("home") # Specify the URL to redirect to after successfully creating


# Update
class PostUpdateView(UpdateView):
    model = Post # Specify the model to use for updating an existing post
    template_name = "blog/post_form.html" # Specify the template to use for rendering the form
    fields = ["title", "content"] # Specify the fields to include in the form
    success_url = reverse_lazy("home") # Specify the URL to redirect to after successfully updating


# Delete
class PostDeleteView(DeleteView):
    model = Post # Specify the model to use for deleting a post
    template_name = "blog/post_delete.html" # Specify the template to use for rendering the confirmation page
    success_url = reverse_lazy("home") # Specify the URL to redirect to after successfully deleting
