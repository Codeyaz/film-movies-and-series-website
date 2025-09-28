from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import MyUser
from .models import WatchHistory



class MyUserAdmin(UserAdmin):
    model = MyUser
    list_display = [
        'email', 'display_name', 'mobile_number', 'membership_type', 'is_active', 'is_admin', 'gender'
    ]
    list_filter = ['membership_type', 'is_active', 'is_admin', 'gender']
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('اطلاعات شخصی', {'fields': ('display_name', 'date_of_birth', 'gender', 'avatar', 'mobile_number')}),
        ('تنظیمات سایت', {'fields': ('membership_type', 'subscription_start', 'subscription_end', 'language', 'notifications_enabled')}),
        ('سطح دسترسی', {'fields': ('is_active', 'is_admin', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'date_of_birth', 'gender', 'display_name', 'mobile_number')
        }),
    )
    search_fields = ('email', 'display_name', 'mobile_number')
    ordering = ('email',)

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"




@admin.register(WatchHistory)
class WatchHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'watched_on')
    list_filter = ('watched_on',)
    search_fields = ('user__email', 'movie__title')
    list_display_links = ('user',)  # اینجا تعیین شده user لینک باشد

    class Meta:
        verbose_name = "تاریخچه تماشا"
        verbose_name_plural = "تاریخچه تماشای کاربران"

admin.site.register(MyUser, MyUserAdmin)
