import datetime
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from siteconfig.models import SiteSettings, Highlight
from people.models import Leader, FacultyMember
from academics.models import Course, Subject, Material
from news.models import Notice, Event, GalleryAlbum, GalleryItem
from committees.models import Committee, CommitteeMember

MEDIA = Path(settings.MEDIA_ROOT)

# A minimal, valid one-page blank PDF (used only as placeholder content for
# sample Notes / Syllabus / PYQ / Notice files until the admin uploads real ones).
BLANK_PDF = (
    b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n"
    b"2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n"
    b"3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]>>endobj\n"
    b"xref\n0 4\n0000000000 65535 f \n0000000009 00000 n \n"
    b"0000000052 00000 n \n0000000101 00000 n \ntrailer<</Size 4/Root 1 0 R>>\n"
    b"startxref\n164\n%%EOF"
)


def attach_image(field, filename):
    path = MEDIA / filename
    if path.exists():
        with open(path, "rb") as f:
            field.save(path.name, File(f), save=False)


def placeholder_pdf(field, name):
    field.save(name, ContentFile(BLANK_PDF), save=False)


class Command(BaseCommand):
    help = "Seed the database with the real branding/contact details and minimal sample content."

    def handle(self, *args, **options):
        self.seed_site_settings()
        self.seed_highlights()
        self.seed_people()
        self.seed_academics()
        self.seed_news()
        self.seed_committees()
        self.stdout.write(self.style.SUCCESS("Seed data created."))

    # ---------------------------------------------------------------- site
    def seed_site_settings(self):
        s = SiteSettings.load()
        s.university_name = "Sanskaram University"
        s.school_name = "School of Engineering & Technology"
        s.tagline = "Shaping Engineers, Advancing Innovations."
        s.hero_title = "Engineering and Technology"
        s.hero_subtitle = "Shaping Engineers, Advancing Innovations."
        s.about_short_text = (
            "The School of Engineering & Technology at Sanskaram University is committed to academic "
            "excellence, innovation, and research-driven learning. We prepare future-ready engineers "
            "through strong fundamentals, hands-on experience, industry collaboration, and a vibrant "
            "campus culture."
        )
        s.about_full_text = (
            "The School of Engineering & Technology (SOET) at Sanskaram University is committed to "
            "fostering academic excellence, innovation, and industry-oriented technical education. "
            "Founded with the mission to cultivate forward-thinking engineers, our department blends "
            "rigorous theoretical knowledge with extensive hands-on laboratory experiences, "
            "collaborative research, and real-world problem solving."
        )
        s.vision_text = (
            "To be a premier center of technical education and innovation, nurturing global engineering "
            "leaders with ethical values, advanced problem-solving skills, and a commitment to societal "
            "development."
        )
        s.mission_text = (
            "To deliver industry-aligned curriculum and research-driven pedagogy. To provide "
            "state-of-the-art laboratory infrastructure and strong industry collaborations. To encourage "
            "entrepreneurship, innovation, and lifelong learning among students and faculty."
        )
        s.research_achievements_text = ""  # keeps the "Coming Soon" placeholder, per the brief
        s.address = "VPO-Kheri-Taluka Patauda, Jhajjar, Haryana, 124108"
        s.phone_primary = "+91 7056999201"
        s.phone_secondary = "+91 7056999202"
        s.email = "info@sanskaramuniversity.ac.in"
        s.footer_note = "Developed & Maintained by SOET Tech Raftaar"

        if not s.logo:
            attach_image(s.logo, "branding/logo.jpg")
        if not s.powered_by_logo:
            attach_image(s.powered_by_logo, "branding/tech_raftaar.png")
        if not s.hero_image:
            attach_image(s.hero_image, "hero/hero.jpg")
        if not s.about_image:
            attach_image(s.about_image, "about/about.jpg")
        s.save()

    def seed_highlights(self):
        if Highlight.objects.exists():
            return
        data = [
            ("Modern Laboratories", "Well-equipped labs for hands-on learning, research and innovation.", "highlights/labs.jpg"),
            ("Student Projects", "Innovative ideas by our students, built for real-world impact.", "highlights/projects.jpg"),
            ("Achievements", "Awards, recognitions and milestones that inspire us to excel.", "highlights/awards.jpg"),
        ]
        for i, (title, desc, img) in enumerate(data):
            h = Highlight(title=title, description=desc, order=i)
            attach_image(h.image, img)
            h.save()

    # ------------------------------------------------------------- people
    def seed_people(self):
        if not Leader.objects.filter(role="dean").exists():
            dean = Leader(
                role="dean",
                name="Prof. Ganesh Kumar Dixit",
                designation="Dean, School of Engineering & Technology",
                message=("Our goal is to nurture curious minds and skilled professionals who will drive "
                          "innovation and contribute meaningfully to society and industry."),
                bio=("Prof. (Dr.) Ganesh Kumar Dixit is a distinguished academician and researcher, "
                     "currently serving as Dean and Professor in the Faculty of Engineering & Technology "
                     "at Sanskaram University. With over 21 years of academic experience, his expertise "
                     "spans Artificial Intelligence, Neural Networks, Machine Learning, and Pattern "
                     "Recognition. He has authored several research papers and books, holds patents in "
                     "AI-driven applications, and actively contributes to academic research, innovation, "
                     "and the advancement of technology education."),
                order=0,
            )
            attach_image(dean.photo, "people/leaders/dean.jpg")
            dean.save()

        if not Leader.objects.filter(role="hod").exists():
            Leader.objects.create(
                role="hod",
                name="Dr. Nishant Jakhar",
                designation="Head of Department, Engineering & Technology",
                bio="Details will be added soon.",
                order=1,
            )

        if not FacultyMember.objects.exists():
            faculty = [
                ("Prof. Yashpal Yadav", "Professor", ""),
                ("Dr. Prince", "Assistant Professor", ""),
                ("Dr. Sarita", "Assistant Professor", ""),
                ("Mr. Yatin Chopra", "Assistant Professor", ""),
                ("Mr. Rajiv Tiwari", "Assistant Professor", ""),
                ("Mr. Ravindra", "Assistant Professor", ""),
                ("Ms. Soniya", "Assistant Professor", ""),
                ("Ms. Rinku", "Assistant Professor", ""),
                ("Mr. Vicky", "Assistant Professor", ""),
                ("Mr. Anil", "Assistant Professor", ""),
                ("Mr. Sarvesh Kaushik", "Assistant Professor", ""),
                ("Ms. Padmini Katare", "Assistant Professor", ""),
            ]
            for i, (name, designation, spec) in enumerate(faculty):
                FacultyMember.objects.create(
                    name=name, designation=designation, specialization=spec, order=i)

    # ---------------------------------------------------------- academics
    def seed_academics(self):
        if Course.objects.exists():
            return
        courses = [
            ("B.Tech CSE", "Bachelor of Technology in Computer Science & Engineering", "301"),
            ("B.Tech Mechanical Engineering", "Bachelor of Technology in Mechanical Engineering", "302"),
            ("B.Tech Electrical Engineering", "Bachelor of Technology in Electrical Engineering", "303"),
            ("B.Tech ECE", "Bachelor of Technology in Electronics & Communication Engineering", "304"),
            ("B.Tech Civil Engineering", "Bachelor of Technology in Civil Engineering", "305"),
            ("B.Tech IT", "Bachelor of Technology in Information Technology", "306"),
            ("B.Tech AIML", "Bachelor of Technology in Artificial Intelligence & Machine Learning", "311"),
            ("B.Tech Cyber Security", "Bachelor of Technology in Cyber Security", "312"),
            ("B.Tech CTIS", "Bachelor of Technology in Cloud Technology & Information Security", "315"),
            ("B.Tech AIDS", "Bachelor of Technology in Artificial Intelligence & Data Science", "335"),
        ]
        for i, (name, full_name, code) in enumerate(courses):
            course = Course.objects.create(
                name=name, full_name=full_name, code=code,
                degree_type="Undergraduate", duration_semesters=8, order=i)
            # One sample subject per course, with placeholder materials, so the
            # Notes/Syllabus/PYQ flow can be demonstrated end-to-end.
            subject = Subject.objects.create(
                course=course, code=f"{code}-101", name="Semester 1 Core Subject", semester=1, order=0)
            if i == 0:
                for mtype, title in [
                    ("notes", "Unit 1–5 Notes"),
                    ("syllabus", "Semester 1 Syllabus"),
                    ("pyq", "2025 Previous Year Paper"),
                ]:
                    m = Material(subject=subject, material_type=mtype, title=title)
                    placeholder_pdf(m.file, f"{mtype}-sample.pdf")
                    m.save()

    # --------------------------------------------------------------- news
    def seed_news(self):
        today = datetime.date.today()

        if not Notice.objects.exists():
            notices = [
                ("End Semester Examination Schedule", "Examination Cell", today - datetime.timedelta(days=10)),
                ("National Workshop on AI & Machine Learning — Registration Open", "SOET", today - datetime.timedelta(days=14)),
                ("Submission of Minor Project Synopsis for 6th Semester", "Academic Office", today - datetime.timedelta(days=20)),
            ]
            for title, issued_by, date in notices:
                n = Notice(title=title, issued_by=issued_by, date=date)
                placeholder_pdf(n.pdf, "notice-sample.pdf")
                n.save()

        if not Event.objects.exists():
            events = [
                ("SOET Tech Fest", "Annual Technical Symposium", today + datetime.timedelta(days=20),
                 "Campus Auditorium", "09:30 AM Onwards", "news/events/event2.jpg"),
                ("Hackathon: Innovate for Sustainable Future", "24-Hour Innovation Challenge",
                 today + datetime.timedelta(days=35), "Innovation Lab", "10:00 AM Onwards", "news/events/event1.jpg"),
            ]
            for title, category, date, location, time_label, img in events:
                e = Event(title=title, category=category, date=date, location=location, time_label=time_label)
                attach_image(e.image, img)
                e.save()

        if not GalleryAlbum.objects.exists():
            albums = [
                ("Advanced Robotics & AI Research Lab",
                 "Equipped with robotic arms, AI computation systems, IoT boards, and simulation workstations.",
                 "lab", "highlights/labs.jpg"),
                ("Hackathon 2026 — Innovate for Change", "Students collaborating under the open-air tents.",
                 "event", "news/events/event1.jpg"),
                ("Expert Guest Lecture", "Industry expert talk for students.",
                 "event", "news/events/event2.jpg"),
                ("Student Projects Showcase", "Innovative student-built projects on display.",
                 "project", "highlights/projects.jpg"),
            ]
            for i, (title, desc, cat, img) in enumerate(albums):
                album = GalleryAlbum(title=title, description=desc, category=cat, order=i)
                attach_image(album.cover_image, img)
                album.save()
                item = GalleryItem(album=album, caption=title, order=0)
                attach_image(item.image, img)
                item.save()

    # --------------------------------------------------------- committees
    def seed_committees(self):
        if Committee.objects.exists():
            return
        purposes = {
            "Academic Committee": (
                "To ensure effective academic planning, coordination and continuous improvement of "
                "teaching-learning processes, curriculum delivery, and academic standards in the "
                "School of Engineering & Technology."),
        }
        names = [
            "Academic Committee", "Examination Committee", "Anti-Ragging Committee",
            "Sexual Harassment Committee", "Women Cell", "Minority Cell", "SOET Tech Raftaar",
        ]
        for i, name in enumerate(names):
            c = Committee.objects.create(name=name, purpose=purposes.get(name, ""), order=i)
            CommitteeMember.objects.create(committee=c, name="Name", role="coordinator",
                                            designation="To be updated", order=0)
            CommitteeMember.objects.create(committee=c, name="Name", role="member",
                                            designation="To be updated", order=1)
            CommitteeMember.objects.create(committee=c, name="Name", role="member",
                                            designation="To be updated", order=2)
