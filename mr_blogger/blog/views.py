from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.mixins import UserPassesTestMixin
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy

# Add this for the Like functionality
from django.views import View
from django.views.generic import CreateView
from django.views.generic import DeleteView
from django.views.generic import DetailView
from django.views.generic import ListView
from django.views.generic import TemplateView
from django.views.generic import UpdateView

from .models import Blog


class Home(TemplateView):
    template_name = "blog/home.html"


class BlogListView(ListView):
    model = Blog
    template_name = "blog/blog_list.html"
    context_object_name = "blog_list"
    paginate_by = 5


class BlogDetailView(DetailView):
    model = Blog
    template_name = "blog/blog_detail.html"
    context_object_name = "blog_post"

    def get_object(self):
        obj = super().get_object()
        # Session-based view tracking: 'viewed_blogs'
        #  stores IDs of blogs seen in this session
        viewed_blogs = self.request.session.get("viewed_blogs", [])

        if obj.pk not in viewed_blogs:
            obj.view_count += 1
            obj.save()
            viewed_blogs.append(obj.pk)
            self.request.session["viewed_blogs"] = viewed_blogs

        return obj


class BlogCreateView(LoginRequiredMixin, CreateView):
    model = Blog
    fields = ["name", "content", "tags"]
    template_name = "blog/blog_form.html"

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class BlogUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Blog
    fields = ["name", "content", "tags"]
    template_name = "blog/blog_form.html"

    def test_func(self):
        # Only allow the author to edit
        return self.get_object().author == self.request.user


class BlogDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Blog
    success_url = reverse_lazy("blogs:list")
    template_name = "blog/blog_confirm_delete.html"

    def test_func(self):
        # Only allow the author to delete
        return self.get_object().author == self.request.user


class BlogLikeView(LoginRequiredMixin, View):
    def post(self, request, pk):
        blog = Blog.objects.get(pk=pk)
        if blog.likes.filter(id=request.user.id).exists():
            blog.likes.remove(request.user)
        else:
            blog.likes.add(request.user)
        return HttpResponseRedirect(blog.get_absolute_url())
