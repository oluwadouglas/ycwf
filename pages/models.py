# pages/models.py
import os, uuid
from django.db import models
from django.contrib.auth import get_user_model
from django.utils.text import slugify

User = get_user_model()

def _uuid_filename(prefix, filename):
    ext = filename.split('.')[-1]
    return os.path.join(prefix, f"{uuid.uuid4().hex}.{ext}")

def project_image_upload(instance, filename):
    return _uuid_filename('projects', filename)

def blog_image_upload(instance, filename):
    return _uuid_filename('blogs', filename)

def partner_image_upload(instance, filename):
    return _uuid_filename('partners', filename)

def voice_image_upload(instance, filename):
    return _uuid_filename('voices', filename)

def album_image_upload(instance, filename):
    return _uuid_filename('albums', filename)

def donation_icon_upload(instance, filename):
    return _uuid_filename('donations', filename)


class Project(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    image = models.ImageField(upload_to=project_image_upload, blank=True, null=True)
    short_description = models.TextField(blank=True)
    challenge = models.TextField(blank=True)
    solution = models.TextField(blank=True)
    objective = models.TextField(blank=True)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:200]
            slug = base
            counter = 1
            while Project.objects.filter(slug=slug).exists():
                slug = f"{base}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)


class Club(models.Model):
    title = models.CharField(max_length=200)
    location = models.CharField(max_length=255, blank=True)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Blog(models.Model):
    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=260, unique=True, blank=True)
    image = models.ImageField(upload_to=blog_image_upload, blank=True, null=True)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    author_name = models.CharField(max_length=200, blank=True)  # fallback if no user
    published_date = models.DateTimeField(null=True, blank=True)
    content = models.TextField()
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-published_date', '-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:240]
            slug = base
            counter = 1
            while Blog.objects.filter(slug=slug).exists():
                slug = f"{base}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)


class PartnerSchool(models.Model):
    title = models.CharField(max_length=250)
    photo = models.ImageField(upload_to=partner_image_upload, blank=True, null=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title


class VoiceOfChange(models.Model):
    profile_pic = models.ImageField(upload_to=voice_image_upload, blank=True, null=True)
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=200, blank=True)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class PhotoAlbum(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Photo(models.Model):
    album = models.ForeignKey(PhotoAlbum, related_name='photos', on_delete=models.CASCADE)
    image = models.ImageField(upload_to=album_image_upload)
    caption = models.CharField(max_length=250, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.album.title} / {self.caption or self.pk}"


class Donation(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    icon = models.ImageField(upload_to=donation_icon_upload, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"Message from {self.full_name} <{self.email}>"
