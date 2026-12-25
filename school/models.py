from django.db import models


class Notice(models.Model):
    CATEGORY_CHOICES = [
        ("general", "সাধারণ"),
        ("admission", "ভর্তি"),
        ("exam", "পরীক্ষা"),
        ("holiday", "ছুটি"),
        ("result", "ফলাফল"),
    ]
    title = models.CharField(max_length=255)
    body = models.TextField(blank=True)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="general")
    published_date = models.DateField()
    is_ticker = models.BooleanField(default=True, help_text="Show in top breaking news ticker")
    attachment_url = models.CharField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-published_date", "-id"]

    def __str__(self):
        return self.title


class NewsEvent(models.Model):
    KIND_CHOICES = [
        ("news", "সংবাদ"),
        ("event", "অনুষ্ঠান"),
    ]
    title = models.CharField(max_length=255)
    summary = models.TextField(blank=True)
    kind = models.CharField(max_length=20, choices=KIND_CHOICES, default="news")
    event_date = models.DateField()
    location = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ["-event_date", "-id"]

    def __str__(self):
        return self.title


class StaffMember(models.Model):
    ROLE_CHOICES = [
        ("head", "প্রধান শিক্ষক"),
        ("teacher", "সহকারী শিক্ষক"),
        ("staff", "কর্মচারী"),
        ("committee", "পরিচালনা পর্ষদ"),
    ]
    name = models.CharField(max_length=150)
    designation = models.CharField(max_length=150)
    role_type = models.CharField(max_length=20, choices=ROLE_CHOICES, default="teacher")
    subject = models.CharField(max_length=150, blank=True)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.name} ({self.designation})"


class GalleryItem(models.Model):
    MEDIA_CHOICES = [
        ("photo", "ছবি"),
        ("video", "ভিডিও"),
    ]
    title = models.CharField(max_length=200)
    media_type = models.CharField(max_length=10, choices=MEDIA_CHOICES, default="photo")
    image_url = models.CharField(max_length=500, blank=True)
    video_url = models.CharField(max_length=500, blank=True)
    caption = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.title


class DownloadItem(models.Model):
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100, default="ফর্ম ও নোটিশ")
    file_url = models.CharField(max_length=500, blank=True)
    published_date = models.DateField()

    class Meta:
        ordering = ["-published_date", "-id"]

    def __str__(self):
        return self.title


class AdmissionApplication(models.Model):
    STATUS_CHOICES = [
        ("pending", "অপেক্ষমাণ"),
        ("approved", "মনোনীত"),
        ("rejected", "বাতিল"),
    ]
    student_name = models.CharField(max_length=150)
    father_name = models.CharField(max_length=150)
    mother_name = models.CharField(max_length=150, blank=True)
    class_applying = models.CharField(max_length=50)
    phone = models.CharField(max_length=30)
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-submitted_at"]

    def __str__(self):
        return f"{self.student_name} - {self.class_applying}"


class FeedbackMessage(models.Model):
    name = models.CharField(max_length=150)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name}: {self.subject}"


class Student(models.Model):
    CLASS_CHOICES = [
        ("প্লে", "প্লে"),
        ("নার্সারি", "নার্সারি"),
        ("প্রথম", "প্রথম শ্রেণি"),
        ("দ্বিতীয়", "দ্বিতীয় শ্রেণি"),
        ("তৃতীয়", "তৃতীয় শ্রেণি"),
        ("চতুর্থ", "চতুর্থ শ্রেণি"),
        ("পঞ্চম", "পঞ্চম শ্রেণি"),
    ]
    name = models.CharField(max_length=150)
    roll_number = models.CharField(max_length=20)
    class_name = models.CharField(max_length=30, choices=CLASS_CHOICES, default="প্রথম")
    section = models.CharField(max_length=20, default="ক")
    guardian_name = models.CharField(max_length=150)
    guardian_phone = models.CharField(max_length=30)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["class_name", "roll_number"]

    def __str__(self):
        return f"{self.name} ({self.class_name} - রোল {self.roll_number})"


class Attendance(models.Model):
    STATUS_CHOICES = [
        ("present", "উপস্থিত"),
        ("absent", "অনুপস্থিত"),
        ("late", "বিলম্বে"),
    ]
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="attendances")
    date = models.DateField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default="present")
    marked_by = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["-date", "student"]
        unique_together = ("student", "date")

    def __str__(self):
        return f"{self.student.name} - {self.date} ({self.get_status_display()})"


class Assignment(models.Model):
    title = models.CharField(max_length=200)
    class_name = models.CharField(max_length=30, choices=Student.CLASS_CHOICES, default="প্রথম")
    subject = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    due_date = models.DateField()
    teacher_name = models.CharField(max_length=150, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} ({self.class_name})"


class AssignmentSubmission(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name="submissions")
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="submissions")
    submission_text = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    grade = models.CharField(max_length=20, blank=True)
    teacher_remark = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ["-submitted_at"]

    def __str__(self):
        return f"{self.student.name} -> {self.assignment.title}"


class ExamResult(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="results")
    exam_name = models.CharField(max_length=100, default="বার্ষিক পরীক্ষা ২০২৬")
    subject = models.CharField(max_length=100)
    marks_obtained = models.PositiveIntegerField()
    total_marks = models.PositiveIntegerField(default=100)
    grade = models.CharField(max_length=10, blank=True)

    class Meta:
        ordering = ["student", "subject"]

    def __str__(self):
        return f"{self.student.name} - {self.subject}: {self.marks_obtained}/{self.total_marks}"


class Certificate(models.Model):
    CERT_CHOICES = [
        ("testimonial", "প্রশংসাপত্র (Testimonial)"),
        ("transfer", "ছাড়পত্র (Transfer Certificate)"),
        ("character", "চারিত্রিক সনদ (Character Certificate)"),
        ("merit", "মেধা সনদ (Merit Certificate)"),
    ]
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="certificates")
    cert_type = models.CharField(max_length=30, choices=CERT_CHOICES, default="testimonial")
    certificate_no = models.CharField(max_length=50)
    issue_date = models.DateField()
    remarks = models.TextField(blank=True)

    class Meta:
        ordering = ["-issue_date", "-id"]

    def __str__(self):
        return f"{self.student.name} - {self.get_cert_type_display()}"


class FeeRecord(models.Model):
    STATUS_CHOICES = [
        ("paid", "পরিশোধিত"),
        ("unpaid", "বকেয়া"),
    ]
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="fees")
    month = models.CharField(max_length=50)
    amount = models.PositiveIntegerField(default=500)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default="unpaid")
    paid_date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return f"{self.student.name} - {self.month} ({self.get_status_display()})"
