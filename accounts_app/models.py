from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.db import models
from django.conf import settings

class MyUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('آدرس ایمیل باید وارد شود')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        #extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        return self.create_user(email, password, **extra_fields)

class MyUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(
        verbose_name='آدرس ایمیل',
        max_length=255,
        unique=True,
    )
    mobile_number = models.CharField(
        verbose_name='شماره موبایل',
        max_length=15,
        unique=True,
        null=True,
        blank=True,
        help_text='شماره موبایل را با کد کشور وارد کنید (مثلاً 09123456789)'
    )
    date_of_birth = models.DateField(verbose_name='تاریخ تولد',)
    is_active = models.BooleanField(default=True,verbose_name='فعال بودن کاربر',)
    is_admin = models.BooleanField(default=False,verbose_name='کارمند سایت',)
    is_staff=models.BooleanField(default=True,verbose_name='مدیر سایت',)

    display_name = models.CharField(max_length=100, blank=True, null=True,verbose_name='نام و نام خانوادگی',)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True,verbose_name='عکس پروفایل',)
    membership_type = models.CharField(max_length=20, choices=[
        ('free','رایگان'),
        ('one','یک ماهه'),
        ('three','سه ماهه'),
        ('six','شش ماهه'),
        ('one-year','یک ساله'),
        ('premium','ویژه'),
    ], default='free',verbose_name='نوع اشتراک',)
    subscription_start = models.DateField(blank=True, null=True,verbose_name='تاریخ شروع اشتراک',)
    subscription_end = models.DateField(blank=True, null=True,verbose_name='تاریخ پایان اشتراک',)
    favorites = models.ManyToManyField('home_app.Movie', blank=True, related_name='favorite_users',verbose_name='علاقه مندی',)
    watch_history = models.ManyToManyField('home_app.Movie', blank=True, related_name='history_users', through='WatchHistory',verbose_name='تاریخچه تماشا',)
    language = models.CharField(max_length=10, choices=[
        ('fa', 'فارسی'),
        ('en', 'English'),
    ], default='fa',verbose_name='زبان',)
    notifications_enabled = models.BooleanField(default=True)
    GENDER_CHOICES = (
        ('male', 'مرد'),
        ('female', 'زن'),
        ('other', 'سایر'),
    )
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='male',verbose_name='جنسیت',)

    objects = MyUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['date_of_birth','gender','mobile_number']

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"
   # @property
    #def is_staff(self):
     #   return self.is_admin



from django.db import models
from django.conf import settings

class WatchHistory(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,null=True, verbose_name = "کاربر")
    movie = models.ForeignKey('home_app.Movie', on_delete=models.CASCADE, verbose_name = "فیلم")
    watched_on = models.DateTimeField(auto_now_add=True, verbose_name = "زمان تماشا")  # زمان مشاهده فیلم

    class Meta:
        verbose_name = "تاریخچه تماشا"
        verbose_name_plural = "تاریخچه تماشای فیلم کاربران"
        unique_together = ('user', 'movie')  # برای جلوگیری از تکرار رکورد

    def __str__(self):
        return f"{self.user.email} watched {self.movie.title} on {self.watched_on}"
