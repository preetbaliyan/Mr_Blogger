from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from taggit.managers import TaggableManager


class Blog(models.Model):
    name = models.CharField(_("Blog name"), max_length=50)
    content = models.TextField(_("Blog content"))
    tags = TaggableManager(blank=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="blogs",
    )

    # New Fields
    view_count = models.PositiveIntegerField(default=0)
    likes = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="blog_likes",
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-view_count", "-created_at"]  # Default ordering by views
        verbose_name = _("Blog")
        verbose_name_plural = _("Blogs")

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("blogs:detail", kwargs={"pk": self.pk})

    @property
    def total_likes(self):
        return self.likes.count()
