from django.db import models

# Create your models here.
class Blog(models.Model):
    """Model definition for Blog."""

    name = models.CharField(_("Blog name"), max_length=50)
    content = models.TextField(_("Blog content"))


    class Meta:
        """Meta definition for Blog."""

        verbose_name = 'Blog'
        verbose_name_plural = 'Blogs'

    def __str__(self):
        """Unicode representation of Blog."""
        return self.name


