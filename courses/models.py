from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    """
    Bảng quản lý thông tin khóa học trong hệ thống
    """
    title = models.CharField(max_length=200, verbose_name="Tên khóa học")
    description = models.TextField(verbose_name="Mô tả khóa học")
    category = models.CharField(max_length=100, verbose_name="Danh mục môn học")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngày tạo")

    def __str__(self):
        return self.title

class UserProgress(models.Model):
    """
    Bảng lưu vết tiến độ học tập của từng sinh viên đối với từng khóa học
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Sinh viên")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name="Khóa học")
    progress_percent = models.IntegerField(default=0, verbose_name="Phần trăm hoàn thành (%)")
    is_completed = models.BooleanField(default=False, verbose_name="Trạng thái hoàn thành")

    def __str__(self):
        return f"{self.user.username} - {self.course.title} ({self.progress_percent}%)"

class QuizResult(models.Model):
    """
    Bảng lưu trữ lịch sử kết quả các bài kiểm tra trắc nghiệm / đánh giá năng lực
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Sinh viên")
    quiz_title = models.CharField(max_length=200, verbose_name="Tên bài kiểm tra")
    score = models.FloatField(verbose_name="Điểm số đạt được")
    total_questions = models.IntegerField(verbose_name="Tổng số câu hỏi")
    submitted_at = models.DateTimeField(auto_now_add=True, verbose_name="Thời gian nộp bài")

    def __str__(self):
        return f"{self.user.username} - {self.quiz_title}: {self.score} điểm"

class UserStudyProfile(models.Model):
    """
    Bảng mở rộng quản lý tổng số giờ học và điểm tích lũy của sinh viên trên hệ thống
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Sinh viên")
    total_study_hours = models.FloatField(default=12.5, verbose_name="Tổng số giờ học")
    total_score = models.FloatField(default=85.0, verbose_name="Điểm tích lũy")
    streak_days = models.IntegerField(default=5, verbose_name="Số ngày học liên tục")

    def __str__(self):
        return f"Hồ sơ học tập của {self.user.username}"

class QuizAttempt(models.Model):
    """
    Bảng lưu lịch sử làm bài thi trắc nghiệm chi tiết để phân tích điểm yếu
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Sinh viên")
    subject_name = models.CharField(max_length=100, verbose_name="Tên môn học")
    score = models.FloatField(verbose_name="Điểm số đạt được")
    weak_topic = models.CharField(max_length=200, blank=True, null=True, verbose_name="Chuyên đề cần cải thiện")
    submitted_at = models.DateTimeField(auto_now_add=True, verbose_name="Thời gian nộp bài")

    def __str__(self):
        return f"{self.user.username} - {self.subject_name}: {self.score} điểm"