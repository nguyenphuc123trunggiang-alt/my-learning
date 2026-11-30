from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('courses/', views.course_list_view, name='course_list'),
    path('books/', views.book_list_view, name='book_list'),
    path('community/', views.community_view, name='community'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('profile/', views.profile_dashboard_view, name='profile'),
    path('quiz/', views.take_quiz_view, name='quiz'),
    path('study-stats/', views.study_stats_view, name='study_stats'),
    path('leaderboard/', views.leaderboard_view, name='leaderboard'),       # <-- Đã thêm định tuyến này
    path('recommendations/', views.smart_recommendation_view, name='recommendations'), # <-- Đã thêm định tuyến này
]