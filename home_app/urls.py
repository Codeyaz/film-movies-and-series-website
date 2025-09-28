from django.urls import path
from .views import MovieListView, MovieDetailView, SeriesDetailView, MoviesView, SmartSearchView

urlpatterns = [
    path('', MovieListView.as_view(), name='movie_home'),
    path('movie/<int:pk>/', MovieDetailView.as_view(), name='movie_detail'),
    path('movies/<str:country_code>/<str:type>/', MoviesView.as_view(), name='movies_list'),
    path('series/<int:pk>/', SeriesDetailView.as_view(), name='series_detail'),
    path('search/', SmartSearchView.as_view(), name='search'),
]
