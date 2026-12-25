from datetime import date
from django.core.management.base import BaseCommand
from school.models import (
    Notice,
    NewsEvent,
    StaffMember,
    GalleryItem,
    DownloadItem,
)


class Command(BaseCommand):
    help = "Seed initial data for Notun Kuri Model Non-Government Primary School"

    def handle(self, *args, **options):
        if Notice.objects.exists():
            self.stdout.write(self.style.WARNING("Database already seeded."))
            return

        notices = [
            ("২০২৬ শিক্ষাবর্ষে ভর্তি কার্যক্রম শুরু হয়েছে (প্লে থেকে পঞ্চম শ্রেণি)", "admission", date(2026, 12, 18), True, "আগ্রহী অভিভাবকদের বিদ্যালয় অফিস অথবা অনলাইন ভর্তি ফর্মের মাধ্যমে আবেদন করার জন্য অনুরোধ করা হলো।"),
            ("বার্ষিক পরীক্ষার ফলাফল প্রকাশ সংক্রান্ত বিজ্ঞপ্তি", "result", date(2026, 12, 15), True, "সকল শ্রেণির বার্ষিক পরীক্ষার ফলাফল আগামী সপ্তাহে প্রকাশ করা হবে।"),
            ("শীতকালীন ছুটি ও নতুন বছরের ক্লাস শুরুর সময়সূচি", "holiday", date(2026, 12, 10), True, "শীতকালীন ছুটি শেষে যথাসময়ে নিয়মিত শ্রেণি কার্যক্রম শুরু হবে।"),
            ("অভিভাবক সমাবেশ ও মতবিনিময় সভা", "general", date(2026, 12, 5), False, "সকল অভিভাবকদের উপস্থিত থাকার জন্য বিশেষভাবে অনুরোধ করা যাচ্ছে।"),
        ]
        for title, cat, dt, ticker, body in notices:
            Notice.objects.create(title=title, category=cat, published_date=dt, is_ticker=ticker, body=body)

        events = [
            ("মহান বিজয় দিবস উদযাপন ও সাংস্কৃতিক অনুষ্ঠান", "event", date(2026, 12, 16), "বিদ্যালয় প্রাঙ্গণ", "জাতীয় পতাকা উত্তোলন, আলোচনা সভা ও শিক্ষার্থীদের অংশগ্রহণে সাংস্কৃতিক অনুষ্ঠান।"),
            ("বার্ষিক ক্রীড়া ও পুরস্কার বিতরণী অনুষ্ঠান", "event", date(2026, 11, 28), "বিদ্যালয় মাঠ", "বিভিন্ন ক্রীড়া প্রতিযোগিতা ও বিজয়ীদের মাঝে পুরস্কার বিতরণ।"),
            ("বিনামূল্যে পাঠ্যবই বিতরণ উৎসব ২০২৬", "news", date(2026, 1, 1), "বিদ্যালয় প্রাঙ্গণ", "সকল শিক্ষার্থীর মাঝে নতুন বছরের পাঠ্যবই বিতরণ করা হয়েছে।"),
        ]
        for title, kind, dt, loc, summary in events:
            NewsEvent.objects.create(title=title, kind=kind, event_date=dt, location=loc, summary=summary)

        staff_list = [
            ("মোঃ হারুন-অর-রশিদ", "প্রধান শিক্ষক", "head", "পরিচালনা ও বাংলা", "01964-460332", "mdharun031985@gmail.com", 1),
            ("মোছাঃ রোকেয়া খাতুন", "সহকারী শিক্ষক", "teacher", "ইংরেজি", "01737-288309", "", 2),
            ("মোঃ আতাউর রহমান", "সহকারী শিক্ষক", "teacher", "গণিত ও বিজ্ঞান", "", "", 3),
            ("মোছাঃ সালমা বেগম", "সহকারী শিক্ষক", "teacher", "বাংলা ও সমাজ", "", "", 4),
            ("মোঃ কামরুল ইসলাম", "অফিস সহকারী", "staff", "দাপ্তরিক কাজ", "", "", 5),
            ("আলহাজ্ব মোঃ আব্দুল করিম", "সভাপতি, পরিচালনা পর্ষদ", "committee", "", "", "", 6),
        ]
        for name, desig, rtype, subj, phone, email, order in staff_list:
            StaffMember.objects.create(
                name=name, designation=desig, role_type=rtype,
                subject=subj, phone=phone, email=email, order=order
            )

        DownloadItem.objects.create(title="ভর্তি আবেদন ফর্ম ২০২৬", category="ভর্তি ফর্ম", published_date=date(2026, 12, 1))
        DownloadItem.objects.create(title="বার্ষিক ক্লাস রুটিন ২০২৬", category="রুটিন", published_date=date(2026, 1, 5))
        DownloadItem.objects.create(title="বার্ষিক ছুটির তালিকা ২০২৬", category="ক্যালেন্ডার", published_date=date(2026, 1, 1))

        GalleryItem.objects.create(title="বিদ্যালয় ভবন ও প্রাঙ্গণ", media_type="photo", caption="নতুন কুঁড়ি মডেল বে-সরকারি প্রাথমিক বিদ্যালয়")
        GalleryItem.objects.create(title="বার্ষিক ক্রীড়া প্রতিযোগিতা", media_type="photo", caption="শিক্ষার্থীদের অংশগ্রহণ")

        self.stdout.write(self.style.SUCCESS("Successfully seeded Notun Kuri school data!"))
