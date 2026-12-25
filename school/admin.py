from django.contrib import admin
from .models import (
    Notice,
    NewsEvent,
    StaffMember,
    GalleryItem,
    DownloadItem,
    AdmissionApplication,
    FeedbackMessage,
)


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "published_date", "is_ticker")
    list_filter = ("category", "is_ticker")
    search_fields = ("title", "body")


@admin.register(NewsEvent)
class NewsEventAdmin(admin.ModelAdmin):
    list_display = ("title", "kind", "event_date", "location")
    list_filter = ("kind",)
    search_fields = ("title", "summary")


@admin.register(StaffMember)
class StaffMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "designation", "role_type", "phone", "order")
    list_filter = ("role_type",)
    search_fields = ("name", "designation")


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ("title", "media_type", "created_at")
    list_filter = ("media_type",)


@admin.register(DownloadItem)
class DownloadItemAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "published_date")


@admin.register(AdmissionApplication)
class AdmissionApplicationAdmin(admin.ModelAdmin):
    list_display = ("student_name", "class_applying", "phone", "status", "submitted_at")
    list_filter = ("status", "class_applying")
    search_fields = ("student_name", "father_name", "phone")


@admin.register(FeedbackMessage)
class FeedbackMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "subject", "phone", "created_at")

from .models import (
    Student,
    Attendance,
    Assignment,
    AssignmentSubmission,
    ExamResult,
    Certificate,
    FeeRecord,
)

admin.site.register(Student)
admin.site.register(Attendance)
admin.site.register(Assignment)
admin.site.register(AssignmentSubmission)
admin.site.register(ExamResult)
admin.site.register(Certificate)
admin.site.register(FeeRecord)
