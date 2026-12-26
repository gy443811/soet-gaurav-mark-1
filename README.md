# Sanskaram University — School of Engineering & Technology (SOET) Website

A full Django (backend) + HTML/CSS/JS (frontend) website for SOET, built to match the
provided design (navy `#06234e` / gold `#e5b82e` theme) with **everything editable from
the Django admin panel** — no public login, admin-only.

The project ships pre-loaded with the real content you provided (address, phone numbers,
Dean's details, faculty list, subject codes, committees, your logo and photos) plus a
few clearly-labelled placeholder items (e.g. "Coming soon" for Research & Achievements)
that you can replace any time from the admin panel.

## 1. Setup

```bash
# from inside this folder
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate        # not needed if db.sqlite3 is already included
python manage.py runserver
```

Open the site at **http://127.0.0.1:8000/**
Open the admin panel at **http://127.0.0.1:8000/admin/**

### Admin login (already created)
- Username: `admin`
- Password: `SOETadmin@2026`

**Change this password immediately** (Admin panel → top-right → your username → change
password), or create your own superuser instead:
```bash
python manage.py createsuperuser
```

If you start from a fresh/empty database instead of the included `db.sqlite3`, run:
```bash
python manage.py migrate
python manage.py seed_data      # loads the real content in one go
python manage.py createsuperuser
```

## 2. What's editable from the admin panel

Every dynamic piece of the site lives in Django's built-in admin — no coding needed to
update content:

| Admin section | Controls |
|---|---|
| **Site Settings** (singleton, auto-opens) | University/school name, logo, "Powered by Tech Raftaar" badge, hero banner image/text, About text, Vision & Mission, Research & Achievements (leave blank = "Coming soon"), academic calendar PDF, address/phone/email shown in every footer |
| **Highlights** | The 3 "Department Highlights" cards on Home (image, title, description) |
| **Leaders** | Dean and HOD — name, designation, photo, home-page quote, full bio, LinkedIn link |
| **Faculty Members** | Add/edit/remove faculty — name, designation, specialization (powers the filter dropdown), photo, LinkedIn link |
| **Courses** | Add a programme (e.g. B.Tech CSE), its branch code, degree type, duration |
| **Subjects** | Add subjects per course + semester, each with a code |
| **Materials** | Upload Notes / Syllabus / PYQ files per subject (shown as download buttons) |
| **Notices** | Title, issued-by, date, PDF (or image) — shown on Home and News page |
| **Events** | Title, category, date, time, location, image — automatically moves out of "Upcoming" once the date passes |
| **Gallery Albums / Items** | Create an album (event / lab / research / project), upload any number of photos or short videos into it |
| **Committees / Committee Members** | Add a committee, its purpose text, and its members (Coordinator / Member) |

Everything supports image and PDF/video uploads directly in the admin forms — Pillow
handles the image processing.

## 3. Project structure

```
sanskaram_soet/
├── manage.py
├── requirements.txt
├── sanskaram_soet/        # project settings & URL routing
├── siteconfig/            # site-wide settings, Home & About views
├── people/                 # Dean/HOD + Faculty directory
├── academics/              # Courses → Subjects → Materials
├── news/                   # Notices, Events, Gallery
├── committees/              # Committees & Members
├── templates/base.html     # shared header / nav / footer
├── static/css/style.css    # full navy & gold theme
├── static/js/main.js       # nav toggle, carousel, faculty filter, committee tabs, lightbox
└── media/                  # uploaded images/PDFs (served at /media/ in dev)
```

## 4. Notes on the current placeholder content

- **Research & Achievements** (About page) — intentionally left blank, as agreed; shows
  a "Coming soon" card until you add text in Site Settings.
- **Committees** — purpose text is filled in only for the Academic Committee as an
  example; the rest say "Details will be updated soon" until you edit them. All
  committee members are seeded as "Name — To be updated" placeholders; edit or delete
  them and add the real members (name, role, designation) from the admin panel.
- **Notes/Syllabus/PYQ files** are a placeholder blank PDF for the first course only
  (B.Tech CSE), just to demonstrate the download flow end-to-end — upload the real
  files per subject from the admin panel.
- **Faculty photos** are blank except where you supplied one (the Dean). Upload faculty
  photos any time from Admin → Faculty Members.

## 5. Deploying for real use

This ships with Django's built-in development server, which prints a warning that it
is **not for production**. Before putting this on the open internet:
- Set `DEBUG = False` in `sanskaram_soet/settings.py`
- Set `ALLOWED_HOSTS` to your real domain (currently `["*"]` for easy local testing)
- Set a fresh, secret `SECRET_KEY`
- Serve it behind a real web server (e.g. Gunicorn + Nginx) and use a proper media/static
  file setup
- Switch to a production database if you expect heavy traffic (SQLite, included here, is
  fine for a small department site)

Happy to help with any of this, or with wiring up custom domains/hosting, whenever
you're ready.
