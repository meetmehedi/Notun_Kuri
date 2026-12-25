from datetime import date
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import get_object_or_404, redirect, render
from .models import (
    AdmissionApplication,
    Assignment,
    AssignmentSubmission,
    Attendance,
    Certificate,
    DownloadItem,
    ExamResult,
    FeedbackMessage,
    FeeRecord,
    GalleryItem,
    NewsEvent,
    Notice,
    StaffMember,
    Student,
)

PAGE_META = {
    "about": ("বিদ্যালয় পরিচিতি", "নতুন কুঁড়ি মডেল বে-সরকারি প্রাথমিক বিদ্যালয় ২০১৮ সালে সস্তার বাজার, মহেশপুর, ঝিনাইদহে প্রতিষ্ঠিত হয়।"),
    "academic": ("একাডেমিক তথ্য", "প্লে থেকে পঞ্চম শ্রেণি পর্যন্ত জাতীয় শিক্ষাক্রম ও পাঠ্যপুস্তক বোর্ডের (NCTB) সিলেবাস অনুযায়ী পাঠদান করা হয়।"),
    "achieve": ("কৃতিত্ব ও অর্জন", "আমাদের বিদ্যালয়ের শিক্ষার্থীরা প্রতি বছর প্রাথমিক বৃত্তি ও বিভিন্ন সহ-শিক্ষা কার্যক্রমে কৃতিত্বের স্বাক্ষর রাখছে।"),
    "admin": ("প্রশাসন", "বিদ্যালয় পরিচালনা পর্ষদ ও প্রধান শিক্ষকের তত্ত্বাবধানে সকল প্রশাসনিক কার্যক্রম পরিচালিত হয়।"),
    "admission": ("ভর্তি তথ্য", "২০২৬ শিক্ষাবর্ষে প্লে থেকে পঞ্চম শ্রেণিতে ভর্তি চলছে।"),
    "app": ("মোবাইল অ্যাপ", "বিদ্যালয়ের অফিসিয়াল অ্যাপ শীঘ্রই আসছে।"),
    "calendar": ("একাডেমিক ক্যালেন্ডার", "সরকারি ও বিদ্যালয়ের নির্ধারিত ছুটির তালিকা অনুযায়ী বার্ষিক একাডেমিক ক্যালেন্ডার অনুসরণ করা হয়।"),
    "contact": ("যোগাযোগ", "সস্তার বাজার, মহেশপুর, ঝিনাইদহ।"),
    "download": ("ডাউনলোড", "প্রয়োজনীয় ফর্ম ও রুটিন ডাউনলোড করুন।"),
    "exam-routine": ("পরীক্ষার রুটিন", "অর্ধবার্ষিক ও বার্ষিক পরীক্ষার সময়সূচি।"),
    "gallery": ("ফটো ও ভিডিও গ্যালারি", "বিদ্যালয়ের বিভিন্ন অনুষ্ঠানের স্থিরচিত্র।"),
    "links": ("গুরুত্বপূর্ণ লিংক", "প্রাথমিক শিক্ষা অধিদপ্তর ও অন্যান্য শিক্ষা বিষয়ক ওয়েবসাইট।"),
    "news": ("সংবাদ ও অনুষ্ঠান", "বিদ্যালয়ের সাম্প্রতিক সংবাদ ও অনুষ্ঠানসমূহ।"),
    "notice": ("নোটিশ বোর্ড", "সকল সাম্প্রতিক নোটিশ ও বিজ্ঞপ্তি।"),
    "routine": ("ক্লাস রুটিন", "সকল শ্রেণির দৈনিক ক্লাস রুটিন।"),
    "slist": ("শিক্ষার্থী তালিকা", "শ্রেণিভিত্তিক শিক্ষার্থীদের তালিকা।"),
    "staff": ("শিক্ষক ও কর্মচারী", "আমাদের অভিজ্ঞ শিক্ষকমণ্ডলী ও কর্মচারীবৃন্দ।"),
    "students": ("শিক্ষার্থী কর্নার", "শিক্ষার্থীদের জন্য প্রয়োজনীয় তথ্য ও নির্দেশিকা।"),
}


def _base_context(active_page="home"):
    return {
        "active_page": active_page,
        "ticker_notices": Notice.objects.filter(is_ticker=True)[:6],
    }


def home(request):
    ctx = _base_context("home")
    ctx.update({
        "recent_notices": Notice.objects.all()[:5],
        "recent_events": NewsEvent.objects.all()[:4],
        "staff_count": StaffMember.objects.count(),
    })
    return render(request, "school/home.html", ctx)


def web_page(request):
    p = request.GET.get("p", "about")
    if p == "contact" and request.method == "POST":
        FeedbackMessage.objects.create(
            name=request.POST.get("name", ""),
            phone=request.POST.get("phone", ""),
            subject=request.POST.get("subject", ""),
            message=request.POST.get("message", ""),
        )
        messages.success(request, "আপনার বার্তা সফলভাবে পাঠানো হয়েছে। ধন্যবাদ!")
        return redirect("/page/?p=contact")

    title, desc = PAGE_META.get(p, ("তথ্য", "নতুন কুঁড়ি মডেল বে-সরকারি প্রাথমিক বিদ্যালয়।"))
    ctx = _base_context(p)
    ctx.update({
        "page_key": p,
        "page_title": title,
        "page_description": desc,
        "notices": Notice.objects.all(),
        "staff_list": StaffMember.objects.all(),
        "events": NewsEvent.objects.all(),
        "downloads": DownloadItem.objects.all(),
        "gallery_items": GalleryItem.objects.all(),
        "students": Student.objects.filter(is_active=True),
    })
    if p == "search":
        q = request.GET.get("q", "").strip()
        ctx["page_title"] = "অনুসন্ধান"
        ctx["query"] = q
        ctx["search_notices"] = Notice.objects.filter(title__icontains=q) if q else []
    return render(request, "school/page.html", ctx)


def public_view(request):
    view = request.GET.get("view", "admission")
    if view == "admission" and request.method == "POST":
        AdmissionApplication.objects.create(
            student_name=request.POST.get("student_name", ""),
            father_name=request.POST.get("father_name", ""),
            mother_name=request.POST.get("mother_name", ""),
            class_applying=request.POST.get("class_applying", ""),
            phone=request.POST.get("phone", ""),
            address=request.POST.get("address", ""),
        )
        messages.success(request, "আপনার ভর্তি আবেদন সফলভাবে জমা হয়েছে! বিদ্যালয় থেকে শীঘ্রই যোগাযোগ করা হবে।")
        return redirect("/public/?view=admission")

    titles = {
        "admission": "অনলাইন ভর্তি আবেদন",
        "merit": "মেধা তালিকা",
        "summary": "ফলাফল সারসংক্ষেপ",
    }
    ctx = _base_context("admission")
    ctx.update({
        "page_key": f"public_{view}",
        "page_title": titles.get(view, "পাবলিক পোর্টাল"),
        "page_description": "অনলাইন ভর্তি ও ফলাফল সংক্রান্ত তথ্য।",
    })
    return render(request, "school/page.html", ctx)


def portal_view(request):
    role = request.GET.get("as", "student")
    if role not in ("head", "teacher", "student", "parent"):
        role = "student"

    if request.method == "POST":
        action = request.POST.get("action", "")

        if action == "add_staff":
            StaffMember.objects.create(
                name=request.POST.get("name", ""),
                designation=request.POST.get("designation", "সহকারী শিক্ষক"),
                role_type=request.POST.get("role_type", "teacher"),
                subject=request.POST.get("subject", ""),
                phone=request.POST.get("phone", ""),
            )
            messages.success(request, "নতুন শিক্ষক/কর্মচারী সফলভাবে যুক্ত করা হয়েছে।")

        elif action == "remove_staff":
            staff_id = request.POST.get("staff_id")
            StaffMember.objects.filter(id=staff_id).delete()
            messages.success(request, "শিক্ষক/কর্মচারী তালিকা থেকে অপসারণ করা হয়েছে।")

        elif action == "approve_admission":
            app_obj = get_object_or_404(AdmissionApplication, id=request.POST.get("app_id"))
            app_obj.status = "approved"
            app_obj.save()
            roll = str(Student.objects.filter(class_name=app_obj.class_applying).count() + 1).zfill(2)
            Student.objects.create(
                name=app_obj.student_name,
                roll_number=roll,
                class_name=app_obj.class_applying,
                guardian_name=app_obj.father_name,
                guardian_phone=app_obj.phone,
            )
            messages.success(request, f"{app_obj.student_name}-কে ভর্তি অনুমোদন ও শিক্ষার্থী তালিকায় যুক্ত করা হয়েছে।")

        elif action == "issue_certificate":
            student = get_object_or_404(Student, id=request.POST.get("student_id"))
            cert_no = f"NK-{date.today().year}-{Certificate.objects.count() + 1:03d}"
            Certificate.objects.create(
                student=student,
                cert_type=request.POST.get("cert_type", "testimonial"),
                certificate_no=cert_no,
                issue_date=date.today(),
                remarks=request.POST.get("remarks", ""),
            )
            messages.success(request, f"{student.name}-এর নামে সনদপত্র ({cert_no}) ইস্যু করা হয়েছে।")

        elif action == "add_notice":
            Notice.objects.create(
                title=request.POST.get("title", ""),
                category=request.POST.get("category", "general"),
                published_date=date.today(),
                body=request.POST.get("body", ""),
                is_ticker=True,
            )
            messages.success(request, "নতুন নোটিশ প্রকাশ করা হয়েছে।")

        elif action == "mark_attendance":
            student = get_object_or_404(Student, id=request.POST.get("student_id"))
            Attendance.objects.update_or_create(
                student=student,
                date=date.today(),
                defaults={
                    "status": request.POST.get("status", "present"),
                    "marked_by": "শ্রেণি শিক্ষক",
                },
            )
            messages.success(request, f"{student.name}-এর আজকের হাজিরা সংরক্ষণ করা হয়েছে।")

        elif action == "create_assignment":
            Assignment.objects.create(
                title=request.POST.get("title", ""),
                class_name=request.POST.get("class_name", "প্রথম"),
                subject=request.POST.get("subject", ""),
                description=request.POST.get("description", ""),
                due_date=request.POST.get("due_date") or date.today(),
                teacher_name=request.POST.get("teacher_name", "শ্রেণি শিক্ষক"),
            )
            messages.success(request, "নতুন অ্যাসাইনমেন্ট/বাড়ির কাজ যুক্ত করা হয়েছে।")

        elif action == "add_result":
            student = get_object_or_404(Student, id=request.POST.get("student_id"))
            marks = int(request.POST.get("marks_obtained", 0))
            grade = "A+" if marks >= 80 else "A" if marks >= 70 else "A-" if marks >= 60 else "B" if marks >= 50 else "C" if marks >= 40 else "F"
            ExamResult.objects.create(
                student=student,
                exam_name=request.POST.get("exam_name", "বার্ষিক পরীক্ষা ২০২৬"),
                subject=request.POST.get("subject", ""),
                marks_obtained=marks,
                total_marks=100,
                grade=grade,
            )
            messages.success(request, f"{student.name}-এর ফলাফল যুক্ত করা হয়েছে।")

        elif action == "submit_assignment":
            assignment = get_object_or_404(Assignment, id=request.POST.get("assignment_id"))
            student = get_object_or_404(Student, id=request.POST.get("student_id"))
            AssignmentSubmission.objects.create(
                assignment=assignment,
                student=student,
                submission_text=request.POST.get("submission_text", ""),
            )
            messages.success(request, "আপনার অ্যাসাইনমেন্ট সফলভাবে জমা দেওয়া হয়েছে!")

        return redirect(f"/portal/?as={role}")

    ctx = _base_context("portal")
    ctx.update({
        "role": role,
        "students": Student.objects.filter(is_active=True),
        "staff_list": StaffMember.objects.all(),
        "admissions": AdmissionApplication.objects.all(),
        "certificates": Certificate.objects.select_related("student").all(),
        "assignments": Assignment.objects.all(),
        "submissions": AssignmentSubmission.objects.select_related("assignment", "student").all()[:10],
        "attendances": Attendance.objects.select_related("student").all()[:20],
        "results": ExamResult.objects.select_related("student").all()[:20],
        "fees": FeeRecord.objects.select_related("student").all()[:20],
        "notices": Notice.objects.all()[:5],
    })
    return render(request, "school/portal.html", ctx)


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username", ""),
            password=request.POST.get("password", ""),
        )
        if user is not None:
            login(request, user)
            messages.success(request, "সফলভাবে লগইন হয়েছে!")
            return redirect("/admin/" if user.is_staff else "/portal/?as=student")
        messages.error(request, "ভুল ইউজারনেম অথবা পাসওয়ার্ড।")
    ctx = _base_context("login")
    ctx.update({
        "page_key": "login",
        "page_title": "লগইন",
    })
    return render(request, "school/page.html", ctx)
