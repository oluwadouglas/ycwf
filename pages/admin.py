# pages/admin.py
from django.contrib import admin
from .models import (
    Project, Club, Blog, PartnerSchool, VoiceOfChange,
    PhotoAlbum, Photo, Donation, ContactMessage
)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_published', 'created_at')
    search_fields = ('title','short_description','challenge','solution','objective')
    prepopulated_fields = {"slug": ("title",)}
    list_filter = ('is_published',)


@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'created_at')
    search_fields = ('title','location')


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title','author','published_date','is_published')
    search_fields = ('title','content','author_name')
    prepopulated_fields = {"slug": ("title",)}
    list_filter = ('is_published','published_date')
    date_hierarchy = 'published_date'


@admin.register(PartnerSchool)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('title',)


@admin.register(VoiceOfChange)
class VoiceAdmin(admin.ModelAdmin):
    list_display = ('name','position')
    search_fields = ('name','position','comment')


class PhotoInline(admin.TabularInline):
    model = Photo
    extra = 1


@admin.register(PhotoAlbum)
class PhotoAlbumAdmin(admin.ModelAdmin):
    list_display = ('title','created_at')
    inlines = [PhotoInline]


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('title',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('full_name','email','created_at','is_read')
    search_fields = ('full_name','email','message')
    list_filter = ('is_read','created_at')
    readonly_fields = ('full_name','email','phone','message','created_at')
