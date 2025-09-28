from datetime import date

from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "عوامل"
        verbose_name_plural = "عوامل فیلم‌"
class Category(models.Model):
    name = models.CharField(max_length=50)


    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "دسته بندی"
        verbose_name_plural = "دسته بندی فیلم‌ها"
class Movie(models.Model):
    MOVIE_TYPE_CHOICES = (
        ('film', 'سینمایی'),
        ('series', 'سریال'),
        ('karton', 'کارتون'),
    )
    QUALITY_CHOICES = (
        ('sd', 'SD'),
        ('hd', 'HD'),
        ('fullhd', 'Full HD'),
        ('uhd', '4K UHD'),
    )
    AGE_RATINGS = (
        ('all', 'همه سنین'),
        ('7+', '7 سال به بالا'),
        ('13+', '13 سال به بالا'),
        ('18+', '18 سال به بالا'),
    )
    LANGUAGE_CHOICES = (
        ('fa', 'فارسی'),
        ('en', 'انگلیسی'),
        ('other', 'سایر'),
    )
    country_CHOICES = (
        ('fa', 'ایران'),
        ('tr', 'ترکیه'),
        ('us', 'امریکا'),
        ('he', 'هند'),
        ('en', 'انگلیس'),
        ('ch', 'چین'),
        ('kr', 'کره'),
        ('other', 'سایر'),
    )

    title = models.CharField(max_length=200,verbose_name='عنوان',db_index=True)
    director = models.ForeignKey(Person, on_delete=models.SET_NULL, null=True, related_name='directed_movies',verbose_name='کارگردان',)
    actors = models.ManyToManyField(Person, related_name='acted_movies', blank=True,verbose_name='بازیگران',)  # حداقل ۵ بازیگر
    producer = models.ForeignKey(Person, on_delete=models.SET_NULL, null=True, related_name='producer',verbose_name='تهیه کننده',)
    writer = models.ForeignKey(Person, on_delete=models.SET_NULL, null=True, related_name='written_movies',verbose_name='نویسنده',)
    movie_type = models.CharField(max_length=10, choices=MOVIE_TYPE_CHOICES,verbose_name='فیلم/سریال',db_index=True,default="film")
    country = models.CharField(max_length=10,choices=country_CHOICES, verbose_name='محصول کشور',default="fa" )
    season = models.PositiveIntegerField(null=True, blank=True,verbose_name='فصل',)
    episode = models.PositiveIntegerField(null=True, blank=True,verbose_name='قسمت',)
    duration = models.CharField(verbose_name='مدت فیلم',max_length=11,help_text='مدت زمان به دقیقه')
    rating = models.FloatField(default=0.0,verbose_name='امتیاز',)
    likes = models.PositiveIntegerField(default=0,verbose_name='تعداد لایک',)
    has_subtitle = models.BooleanField(default=False,verbose_name='زیرنویس',)
    is_censored = models.BooleanField(default=False,verbose_name='سانسور',)
    age_rating = models.CharField(max_length=5, choices=AGE_RATINGS, default='all',verbose_name='رده سنی',)
    quality = models.CharField(max_length=10, choices=QUALITY_CHOICES, default='hd',verbose_name='کیفیت فیلم',)
    language = models.CharField(max_length=10, choices=LANGUAGE_CHOICES, default='fa',verbose_name='زبان فیلم',)
    categories = models.ManyToManyField(Category, blank=True,verbose_name='دسته بندی',)
    summary = models.TextField(verbose_name='خلاصه فیلم',)
    production_year = models.PositiveIntegerField(verbose_name='سال تولید',)
    release_date = models.DateField(verbose_name='تاریخ انتشار',default=date.today)
    views = models.PositiveIntegerField(default=0,verbose_name='تعداد بازدید',db_index=True)

    # لینک تریلر و دانلود
    trailer_url = models.URLField(blank=True, null=True,verbose_name='لینک تریلر',)
    download_link = models.URLField(blank=True, null=True,verbose_name='لینک دانلود فیلم',)

    # دو عکس متفاوت برای فیلم که مدیر می‌تواند بارگذاری کند
    cover_image = models.ImageField(upload_to='movie_covers/', blank=True, null=True,verbose_name='عکس کاور فیلم',)
    secondary_image = models.ImageField(upload_to='movie_secondary/', blank=True, null=True,verbose_name='عکس کوچک فیلم',)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "فیلم"
        verbose_name_plural = "فیلم‌ها"

class Comment(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='comments',verbose_name='نام فیلم',)
    user = models.ForeignKey('accounts_app.MyUser', on_delete=models.CASCADE)
    content = models.TextField(verbose_name='نظر کاربر',)
    created_at = models.DateTimeField(auto_now_add=True,verbose_name='تاریخ ثبت نظر',)

    def __str__(self):
        return f"Comment by {self.user.email} on {self.movie.title}"

    class Meta:
        verbose_name = "نظر کاربر"
        verbose_name_plural = "نظرات کاربران"


