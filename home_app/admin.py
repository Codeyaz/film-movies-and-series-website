from django.contrib import admin
from .models import Movie, Person, Category, Comment

class CommentInline(admin.TabularInline):
    model = Comment
    extra = 1





class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'director', 'production_year', 'rating', 'movie_type')
    list_filter = ('movie_type', 'production_year', 'quality', 'age_rating','country')
    search_fields = ('title', 'director__name', 'actors__name')
    filter_horizontal = ('actors', 'categories')
    inlines = [CommentInline]
    fieldsets = (
        (None, {'fields': ('title', 'movie_type','country', 'season', 'episode', 'duration', 'rating', 'likes')}),
        ('اطلاعات رسانه', {'fields': ('trailer_url', 'download_link', 'cover_image', 'secondary_image')}),
        ('تاریخ و دسته بندی', {'fields': ('production_year', 'release_date', 'language', 'quality', 'age_rating', 'categories')}),
        ('کارگردان و نویسنده', {'fields': ('director', 'producer', 'writer', 'actors')}),
        ('جزئیات فیلم', {'fields': ('summary', 'has_subtitle', 'is_censored', 'views')}),
    )

admin.site.register(Movie, MovieAdmin)
admin.site.register(Person)
admin.site.register(Category)
admin.site.register(Comment)

