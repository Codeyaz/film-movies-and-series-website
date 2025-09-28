import random
from django.utils import timezone
from django.shortcuts import redirect, get_object_or_404
from django.http import HttpResponseBadRequest, request
from accounts_app.models import WatchHistory
from django.db.models import Q
from django.utils.decorators import method_decorator
from django.views.generic import ListView, DetailView
from django.views.decorators.cache import cache_page
from .models import Movie


# ویوی صفحه ی اصلی
@method_decorator(cache_page(60 * 5), name='dispatch')
class MovieListView(ListView):
    model = Movie
    template_name = 'home_app/index.html'
    context_object_name = 'movies'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['popular_movies'] = Movie.objects.order_by('-views')[:10]
        context['latest_movies'] = Movie.objects.order_by('-release_date')[:10]
        context['top_rated_movies'] = Movie.objects.order_by('-rating')[:10]
        context['most_liked_movies'] = Movie.objects.order_by('-likes')[:10]
        context['cartoons'] = Movie.objects.filter(movie_type='karton').order_by('-release_date')[:10]
        context['iranian_movies'] = Movie.objects.filter(country='fa', movie_type='film').order_by('-release_date')[:10]
        context['iranian_series'] = Movie.objects.filter(country='fa', movie_type='series').order_by('-release_date')[
                                    :10]
        context['foreign_series'] = Movie.objects.exclude(country='fa').filter(movie_type='series').order_by(
            '-release_date')[:10]
        context['foreign_film'] = Movie.objects.exclude(country='fa').filter(movie_type='film').order_by(
            '-release_date')[:10]

        # اگر context های سفارشی قبل داشتی، حذف نکن یا تغییر نده
        # مثلاً: context['recommended_movies']
        return context


# ویوی مربوط به جزئیات تک فیلم ها صفحه ی جدید
@method_decorator(cache_page(60 * 5), name='dispatch')
class MovieDetailView(DetailView):
    model = Movie
    template_name = 'home_app/movie-single.html'
    context_object_name = 'movie'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        movie_pk = self.kwargs.get('pk')
        movie = get_object_or_404(Movie, pk=movie_pk)


        # ذخیره تاریخچه تماشا
        if self.request.user.is_authenticated:
            WatchHistory.objects.update_or_create(
                user=self.request.user, movie=movie,
                defaults={'watched_on': timezone.now()}
            )
        else:
            WatchHistory.objects.update_or_create(
                movie=movie,
                defaults={'watched_on': timezone.now()}
                )



        context['latest_movies'] = Movie.objects.order_by('-release_date')[:10]


        # اگر context های سفارشی قبل داشتی، حذف نکن یا تغییر نده
        # مثلاً: context['recommended_movies']
        return context











# ویوی مربوط به صفحه ی فیلم ها- صفحه ی جدید
@method_decorator(cache_page(60 * 5), name='dispatch')
class  MoviesView(ListView):
    model = Movie
    template_name = 'home_app/movie.html'
    context_object_name = 'movies'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)


        #series = context['series']

        # دریافت پارامترهای URL از self.kwargs
        country_code = self.kwargs.get('country_code')
        movie_type = self.kwargs.get('type')

        # اگر می‌خواهی لیست مشخصی از کشورها یا نوع‌ها را داشته باشی می‌توانی مثل قبل داشته باشی
        all_countries = ['fa', 'us', 'tr', 'other', 'kr', 'ch', 'en', 'he']
        all_types = ['film', 'series', 'karton']
        if country_code == 'all':
            countries_filter = [c for c in all_countries if c != 'fa']
        elif country_code in all_countries:
            countries_filter = [country_code]
        else:
            countries_filter = all_countries

        # فیلتر کردن با توجه به پارامترهای دریافت شده
        # یا اگر پارامترها خالی بودند، مقدار پیش‌فرض را استفاده کن
        #countries_filter = [country_code] if country_code in all_countries else all_countries
        types_filter = [movie_type] if movie_type in all_types else all_types

        categorys = ['اکشن', 'جنایی', 'اجتماعی', 'خانوادگی', 'درام', 'عاشقانه', 'کمدی', 'ترسناک', 'انیمیشن', 'بیوگرافی',
                     'تاریخی', 'جنگی', 'شو تلویزیونی', 'علمی تخیلی', 'فانتزی', 'فیلم نوآر', 'کمدی', 'کوتاه',
                     'ماجراجویانه', 'مسابقه تلویزیونی', 'مستند', 'معمایی', 'مهیج', 'موزیکال', 'ورزشی', 'وسترن', 'خبری',
                     ]
        context['recent_movies'] = Movie.objects.filter(country__in=countries_filter, movie_type__in=types_filter).order_by('-release_date')[
                                   :3]
        context['popular_movies'] = Movie.objects.filter(country__in=countries_filter, movie_type__in=types_filter).order_by('-views')[:100]
        context['liked_movies'] = Movie.objects.filter(country__in=countries_filter, movie_type__in=types_filter).order_by('-likes')[:100]
        context['top_rated_movies'] = Movie.objects.filter(country__in=countries_filter, movie_type__in=types_filter).order_by('-rating')[
                                      :100]
        print( context['top_rated_movies'], context['liked_movies'])
        return context










# ویوی مربوط به جزئیات سریال ها صفحه ی جدید
@method_decorator(cache_page(60 * 5), name='dispatch')
class SeriesDetailView(DetailView):
    model = Movie
    template_name = 'home_app/series-single.html'
    context_object_name = 'series'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        series = context['series']
        director_name = series.director.name if series.director else "نا معلوم"

        descriptions = [
            f"""
            فیلم «{series.title}» اثری شاخص از سینمای {series.get_country_display()} است که به کارگردانی هنرمند برجسته، {director_name}، در سال {series.production_year} ساخته شده است.
            این فیلم با ارائه ترکیبی منحصر به فرد از درام و هیجان در ژانر {", ".join(cat.name for cat in series.categories.all())} و بازی درخشان بازیگرانی چون {", ".join(actor.name for actor in series.actors.all()[:5])}، سفری فراموش‌نشدنی به دل داستانی جذاب و مملو از احساسات را به همراه دارد.
            روایت تاثیرگذار و طراحی صحنه‌های چشم‌نواز این اثر، در هر دقیقه از مدت زمان {series.duration} دقیقه، مخاطب را درگیر خود می‌کند و فضایی بی‌نظیر برای تجربه سینمایی خلق می‌کند.
            """,

            f"""
            «{series.title}»، محصول سال {series.production_year} از دل سینمای {series.get_country_display}، با کارگردانی {director_name} و بازیگران تأثیرگذاری همچون {", ".join(actor.name for actor in series.actors.all()[:5])}، یک روایت قدرتمند در ژانر {", ".join(cat.name for cat in series.categories.all())} را ارائه می‌دهد.
            این فیلم با کیفیت {series.get_quality_display()} و زمان {series.duration} دقیقه، تم‌های عمیقی را در بطن داستان به تصویر می‌کشد که مخاطب را به تأمل وا می‌دارد و تجربه‌ای متفاوت را رقم می‌زند.
            """,

            f"""
            در «{series.title}»، کارگردان {director_name} با خلق داستانی جذاب در ژانر {", ".join(cat.name for cat in series.categories.all())}، مخاطب را به سفری پر از احساس و چالش‌های انسانی می‌برد.
            بازیگران اصلی شامل {", ".join(actor.name for actor in series.actors.all()[:5])} هنرنمایی برجسته‌ای ارائه داده‌اند که در مدت {series.duration} دقیقه ظرفیت‌های داستان را به بهترین شکل ممکن نشان می‌دهد.
            کیفیت تصویر {series.get_quality_display()} و موسیقی متن دقیق، ترکیبی جذاب برای تجربه سینمایی کامل ایجاد کرده است.
            """,

            f"""
            «{series.title}» یکی از بهترین آثار سینمای {series.get_country_display()} در سال {series.production_year} است که با بهره‌گیری از بازیگران مطرحی همچون {", ".join(actor.name for actor in series.actors.all()[:5])} و کارگردانی استادانه {director_name} ساخته شده است.
            این فیلم با ژانر {", ".join(cat.name for cat in series.categories.all())} و مدت زمان {series.duration} دقیقه، داستانی ماندگار و پرکشش را روایت می‌کند که توانسته است مخاطبان زیادی را جذب کند.
            """,

            f"""
            اگر به دنبال فیلمی با داستانی عمیق، پر از احساسات واقعی و بازی‌های درخشان هستید، «{series.title}» انتخابی ایده‌آل است.
            این فیلم محصول سینمای {series.get_country_display}، به کارگردانی {director_name} و با بازی اولین بازیگرانی چون {", ".join(actor.name for actor in series.actors.all()[:5])}، با کیفیت {series.get_quality_display()} و ژانر {", ".join(cat.name for cat in series.categories.all())} ساخته شده است.
            تجربه‌ی تماشای این اثر برای هر دوستدار سینما، لحظاتی به یاد ماندنی رقم می‌زند.
            """,

            f"""
            «{series.title}» فیلمی است که با ترکیب هنر، داستان‌سرایی و بازی‌های بی‌نظیر، تصویری متفاوت از زندگی و جامعه ارائه می‌دهد.
            ساخته شده توسط {director_name} در سال {series.production_year}، این فیلم با مدت زمان {series.duration} دقیقه و ژانر {", ".join(cat.name for cat in series.categories.all())}، مخاطبان را با خود همراه می‌کند.
            وجود بازیگرانی چون {", ".join(actor.name for actor in series.actors.all()[:5])} بر جذابیت بیش از پیش این اثر افزوده است.
            """
        ]

        # گرفتن نظرات این فیلم به ترتیب زمان ثبت جدیدترین‌ها اول
        comments = series.comments.order_by('-created_at')
        context['comments'] = comments

        context['latest_movies'] = Movie.objects.filter(movie_type='series').order_by('-release_date')[:10]

        # لیست فصل‌ها
        seasons = Movie.objects.filter(
            title=series.title,
            movie_type='series'
        ).exclude(season__isnull=True).values_list('season', flat=True).distinct().order_by('season')
        context['seasons'] = seasons

        episodes = Movie.objects.filter(
            title=series.title,
            movie_type='series',
        ).exclude(episode__isnull=True).order_by('episode')
        context['episodes'] = episodes
        context['random_description'] = random.choice(descriptions)
        return context








#smart search
@method_decorator(cache_page(60*5), name='dispatch')
class SmartSearchView(ListView):
    model = Movie
    template_name = 'home_app/search_results.html'
    context_object_name = 'movies'
    paginate_by = 20

    def get_queryset(self):
        queryset = Movie.objects.all()
        query = self.request.GET.get('q')
        movie_type = self.request.GET.get('movie_type')
        country = self.request.GET.get('country')
        category = self.request.GET.get('category')
        quality = self.request.GET.get('quality')
        print(query)


        if query:
            keywords = query.split()
            q_object = Q()
            for word in keywords:
                if len(word) >=3 :
                    q_object |= (
                            Q(title__iregex=r'\b{}\b'.format(word)) |
                            #Q(summary__iregex=r'\b\w+\b\s+\b\w+\b') |
                            Q(director__name__icontains=word) |
                            Q(actors__name__icontains=word) |
                            Q(categories__name__icontains=word)
                    )





            queryset = queryset.filter(q_object).distinct()

        if movie_type:
            queryset = queryset.filter(movie_type=movie_type)
        if country:
            queryset = queryset.filter(country=country)
        if category:
            queryset = queryset.filter(categories__name=category)
        if quality:
            queryset = queryset.filter(quality=quality)

        order = self.request.GET.get('order', '-release_date')
        queryset = queryset.order_by(order)

        return queryset






