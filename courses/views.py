
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Course, UserProgress, QuizResult, UserStudyProfile, QuizAttempt

def home_view(request):
    return render(request, 'courses/home.html')

def course_list_view(request):
    search_query = request.GET.get('q', '')
    return render(request, 'courses/courses_list.html', {'search_query': search_query})

def book_list_view(request):
    return render(request, 'courses/books.html')

def community_view(request):
    return render(request, 'courses/community.html')

def login_view(request):
    """
    Xử lý xác thực và đăng nhập tài khoản hệ thống
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('courses:home')
        else:
            messages.error(request, "Tên đăng nhập hoặc mật khẩu không chính xác!")
            
    return render(request, 'courses/login.html')

def register_view(request):
    """
    Xử lý tiếp nhận thông tin từ form đăng ký và lưu vào cơ sở dữ liệu
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email', '')
        password = request.POST.get('password')
        
        # Kiểm tra xem tài khoản đã tồn tại hay chưa
        if User.objects.filter(username=username).exists():
            messages.error(request, "Tên tài khoản này đã được sử dụng, vui lòng chọn tên khác!")
            return render(request, 'courses/register.html')
        
        # Tạo user mới (Django tự động mã hóa mật khẩu bảo mật)
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        
        # Khởi tạo hồ sơ học tập cá nhân cho tài khoản vừa tạo
        UserStudyProfile.objects.get_or_create(user=user)
        
        messages.success(request, "Đăng ký thành công! Vui lòng đăng nhập.")
        return redirect('courses:login')
        
    return render(request, 'courses/register.html')

@login_required(login_url='courses:login')
def profile_dashboard_view(request):
    progress_list = UserProgress.objects.filter(user=request.user)
    quiz_results = QuizResult.objects.filter(user=request.user).order_by('-submitted_at')
    context = {
        'progress_list': progress_list,
        'quiz_results': quiz_results,
    }
    return render(request, 'courses/profile_dashboard.html', context)

@login_required(login_url='courses:login')
def take_quiz_view(request):
    if request.method == 'POST':
        score = 8.5
        QuizResult.objects.create(
            user=request.user,
            quiz_title="Bài thi đánh giá năng lực 30 câu",
            score=score,
            total_questions=30
        )
        QuizAttempt.objects.create(
            user=request.user,
            subject_name="Lập trình & Cấu trúc dữ liệu",
            score=score,
            weak_topic="Tính đa hình và Cây nhị phân"
        )
        return redirect('courses:recommendations')
    return render(request, 'courses/take_quiz.html')

@login_required(login_url='courses:login')
def study_stats_view(request):
    return render(request, 'courses/study_stats.html')

@login_required(login_url='courses:login')
def leaderboard_view(request):
    top_students = UserStudyProfile.objects.all().order_by('-total_score')[:10]
    context = {
        'top_students': top_students,
    }
    return render(request, 'courses/leaderboard.html', context)

@login_required(login_url='courses:login')
def smart_recommendation_view(request):
    latest_attempt = QuizAttempt.objects.filter(user=request.user).order_by('-submitted_at').first()
    context = {
        'latest_attempt': latest_attempt,
    }
    return render(request, 'courses/recommendations.html', context)