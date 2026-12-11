"""All portfolio content lives here. Edit this file; the templates read from it.

Anything in [square brackets] is a placeholder to replace with your own info.
Delete an item from a list to hide it on the site.

Files (PDFs, certificates, screenshots) go in  static/files/
and you write only the file name here, e.g.  "resume.pdf".
Everything in static/files/ is public once the site is online, so blur or leave out
ID numbers, addresses, signatures, and other private details before uploading.
"""

PROFILE = {
    "name": "Allan Jay T. Dequina",
    "short_name": "Allan Jay Dequina",   # shown in the nav
    "initials": "AJ",                # shown when there is no photo
    "role": "4th Year BSIT Student",
    "location": "Pagbilao, Quezon",
    "tagline": "",                   # one line under your name; hidden while empty
    "about": [
        "I'm a fourth-year BS Information Technology student from Pagbilao, Quezon. "
        "This portfolio brings my projects, skills, and background together in one place.",
        "I'm currently looking for a web development OJT / internship where I can apply what I've "
        "learned and keep growing through hands-on work.",
    ],
    "photo": "photo.jpg",                  # e.g. "me.jpg" in static/files/
    "status": "Looking for a Web Development OJT",   # badge above your name; "" hides it
}

PROJECTS_TITLE = "Academic Projects"

# Grouped skills. Rename, add, or remove groups as you like.
SKILLS = {
    # Only what I'm comfortable with; the rest goes under "Currently learning".
    "Languages": ["Python", "HTML & CSS", "Dart", "Kotlin"],
    "Frameworks": ["Django", "Django REST Framework", "Flutter"],
    "Tools": ["Linux"],
    "Currently learning": ["JavaScript", "React", "Node.js", "SQL", "PostgreSQL", "MySQL", "Java"],
    "Creative & Office": ["Video editing", "Photo editing", "PowerPoint"],
    "Soft skills": ["Teamwork", "Communication", "Problem solving"],
}

# --------------------------------------------------- Separate pages
# Resume/CV, Requirements, and Achievements each have their own page.
# True: their menu links always show, even while a page is empty (handy while you
# set things up). Set to False before going online to hide pages that have nothing yet.
SHOW_EMPTY_PAGES = True

# ------------------------------------------------- Resume & CV page (/resume/)
# The CV is built from everything else in this file (profile, education, skills,
# projects, certificates). Visitors can save it as a PDF from the page.
# This is the public version, so it leaves out address, birthday, and phone.
CV = {
    "show": True,
    # False: no Resume & CV page or links on the website. The CV and resume pages still
    # open on this computer (http://127.0.0.1:5000/resume/) so the PDFs can be made.
    "on_website": False,
    "objective": "Fourth-year BS Information Technology student seeking an IT internship where I can "
                 "use what I've learned from web and mobile projects, learn from experienced "
                 "professionals, and keep improving through hands-on work.",
    "references": "Available upon request.",
    # Kept on the Achievements page, but left off the CV to keep it focused on web development.
    "leave_out_certificates": [
        "Basics of Cisco Networking",
        "Improve your productivity and performance with Canva",
        "Generative AI for Students: Ethics & Academic Integrity",
    ],
}

# Extra files under the CV (e.g. a designed resume you made elsewhere).
# Each gets a preview (PDF or image) and a download button. Example:
#   {"label": "Resume", "file": "resume.pdf", "updated": "November 2026"},
RESUME_FILES = []

# ------------------------------------------------ Background (on the home page)
# An empty list hides that part.
BACKGROUND = {
    "education": [
        {"when": "2023 – Present", "title": "BS Information Technology",
         "where": "Manuel S. Enverga University Foundation, Lucena City", "note": "4th year, 1st semester"},
        {"when": "2021 – 2023", "title": "Senior High School", "where": "Pagbilao Academy, Inc.", "note": ""},
        {"when": "2017 – 2021", "title": "Junior High School", "where": "Silangang Malicboy National High School",
         "note": ""},
        {"when": "2011 – 2017", "title": "Elementary", "where": "Binahaan Elementary School", "note": ""},
    ],
    # Empty for now — hidden until you add one. Example:
    #   {"when": "2027", "title": "OJT Trainee", "where": "Company name", "note": "What you did"},
    "experience": [],
}

# ----------------------------------------------- Requirements page (/requirements/)
# type is a short label shown next to the title (PDF, Certificate, Letter, ...)
# Example:
#   {"title": "Certificate of Good Moral Character", "type": "PDF", "date": "2026",
#    "note": "", "file": "good-moral.pdf"},
REQUIREMENTS = []

# ----------------------------------------------- Achievements page (/achievements/)
# Shown in groups, in the order each group first appears below.
# verify: public verification link; includes: courses inside a specialization;
# image: optional photo of the certificate or medal, in static/files/
COURSERA = "https://coursera.org/verify/"
ACHIEVEMENTS = [
    {"group": "Web Development", "kind": "Specialization",
     "title": "MERN Stack Front To Back: Full Stack React, Redux & Node.js", "by": "Packt",
     "date": "May 2026", "verify": COURSERA + "specialization/02B5Z9UPFB6N",
     "includes": ["Backend Development and API Creation", "Frontend Development with React",
                  "Advanced Frontend Development and Deployment"]},
    {"group": "Web Development", "kind": "Course",
     "title": "Django Web Framework", "by": "Meta",
     "date": "Apr 2026", "verify": COURSERA + "LPKL2DVYAVOO"},
    {"group": "Web Development", "kind": "Course",
     "title": "Introduction to Front-End Development", "by": "Meta",
     "date": "Nov 2025", "verify": COURSERA + "6BCAZESX7C8N"},

    {"group": "Mobile Development", "kind": "Course",
     "title": "Flutter and Dart: Developing iOS, Android, and Mobile Apps", "by": "IBM",
     "date": "May 2025", "verify": COURSERA + "HMCHF3F38OJL"},

    {"group": "Databases, Linux & Networking", "kind": "Course",
     "title": "Tools of the Trade: Linux and SQL", "by": "Google",
     "date": "Apr 2026", "verify": COURSERA + "T3TJ3JOKAH8M"},
    {"group": "Databases, Linux & Networking", "kind": "Course",
     "title": "Database Structures and Management with MySQL", "by": "Meta",
     "date": "Nov 2025", "verify": COURSERA + "0BPPIJW1XB60"},
    {"group": "Databases, Linux & Networking", "kind": "Course",
     "title": "Hands-on Introduction to Linux Commands and Shell Scripting", "by": "IBM",
     "date": "Nov 2025", "verify": COURSERA + "3SP3PS0WY7I4"},
    {"group": "Databases, Linux & Networking", "kind": "Course",
     "title": "Basics of Cisco Networking", "by": "LearnQuest",
     "date": "Mar 2025", "verify": COURSERA + "52LBTRH3MT28"},

    {"group": "Programming", "kind": "Course",
     "title": "Introduction to Object-Oriented Programming with Java", "by": "LearnQuest",
     "date": "Nov 2025", "verify": COURSERA + "NBGQGDZ25VJQ"},

    {"group": "Productivity & AI", "kind": "Guided project",
     "title": "Improve your productivity and performance with Canva", "by": "Coursera",
     "date": "May 2025", "verify": COURSERA + "YDAMYPSYDI1N"},
    {"group": "Productivity & AI", "kind": "Course",
     "title": "Generative AI for Students: Ethics & Academic Integrity", "by": "University of Glasgow",
     "date": "Mar 2025", "verify": COURSERA + "XR34JBHC7JFL"},
]
ACHIEVEMENTS_NOTE = "Online course certificates completed through Coursera. Each one can be verified."

# ----------------------------------------------------------------- Projects
# Each project gets its own page at /projects/<slug>/
# image: optional cover screenshot in static/files/
# gallery: optional list of more screenshots in static/files/
# role: your part in the project; leave "" to hide it
PROJECTS = [
    {
        "slug": "optiq",
        "title": "OptiQ",
        "year": "2026",
        "role": "Full-stack developer (frontend & backend) · Team capstone",
        "summary": "An OMR-based examination system for admission and academic testing.",
        "tags": ["Flutter", "Django REST Framework", "OpenCV", "PostgreSQL"],
        "image": None,
        "gallery": [],
        "overview": [
            "OptiQ is our capstone project. It scans multiple-choice answer sheets with a mobile "
            "app and checks them automatically, as an alternative to checking them by hand.",
            "It has a Flutter app for scanning and a Django REST backend that uses OpenCV to read "
            "the shaded bubbles and compute scores.",
        ],
        "highlights": [
            "Answer sheet scanning for admission and academic tests",
            "Automatic checking and scoring against an answer key",
            "Question bank with import, and a Bloom's Taxonomy test blueprint",
            "Item analysis and exportable results",
        ],
        # used on the ATS resume
        "resume_title": "OptiQ: OMR-Based Examination System",
        "resume_bullets": [
            "Worked on both the frontend and backend of a system that scans multiple-choice "
            "answer sheets with a mobile app and checks them automatically.",
            "Built with Flutter and a Django REST Framework API; the backend reads shaded bubbles "
            "with OpenCV and stores data in PostgreSQL.",
            "Features include answer sheet scanning, automatic scoring, a question bank, item "
            "analysis, and exportable results.",
        ],
        "links": [],                 # the repository is private
    },
    {
        "slug": "babana",
        "title": "BabaNa",
        "year": "2026",
        "role": "Solo project",
        "summary": "An iOS app for commuters that sends an alert as you get close to your stop.",
        "tags": ["Swift", "SwiftUI"],
        "image": None,
        "gallery": [],
        "overview": [
            "BabaNa (\"get off now\") lets a commuter set a destination before a trip. "
            "The app follows the phone's location and sends a notification when the destination is near.",
        ],
        "highlights": [
            "Pick a destination by search or on a map",
            "Location tracking with a reminder distance and arrival notification",
            "Saved stops and a list of past trips",
            "Onboarding, sign-in, and registration screens",
        ],
        "resume_title": "BabaNa: Commuter Stop Alert App (iOS)",
        "resume_bullets": [
            "Developed an iOS app in Swift and SwiftUI that tracks location during a trip and "
            "notifies the commuter when the destination is near.",
            "Added destination search, a map picker, saved stops, and trip history.",
        ],
        "links": [{"label": "Source code", "url": "https://github.com/aljaydequina/SwiftU-BabaNa"}],
    },
    {
        "slug": "moment-photo-booth",
        "title": "Moment Photo Booth",
        "year": "2026",
        "role": "Solo project",
        "summary": "A browser-based photo booth with filters, print layouts, and QR photo links.",
        "tags": ["JavaScript", "HTML", "CSS", "Supabase"],
        "image": None,
        "gallery": [],
        "overview": [
            "A photo booth that runs in the browser using the device camera. Guests pick a print design "
            "and filter, take photos after a countdown, then print, download, or get their photos through a QR link.",
        ],
        "highlights": [
            "Camera capture with countdown and live filter preview",
            "Print layouts, PNG download, and printing",
            "Photo upload to Supabase with QR links and retry handling",
            "Plain JavaScript modules with no build step",
        ],
        "resume_title": "Moment Photo Booth (Web App)",
        "resume_bullets": [
            "Built a browser-based photo booth with HTML, CSS, and JavaScript that uses the device "
            "camera, a capture countdown, filters, and print layouts.",
            "Integrated Supabase to upload photos and share them through QR code links.",
        ],
        "links": [{"label": "Source code", "url": "https://github.com/aljaydequina/Photobooth"}],
    },
    {
        "slug": "cropmart",
        "title": "CropMart",
        "year": "2026",
        "role": "Solo project",
        "summary": "An Android marketplace app with buyer and seller features, built for a midterm project.",
        "tags": ["Kotlin", "Jetpack Compose", "Android"],
        "image": None,
        "gallery": [],
        "overview": [
            "CropMart is an Android shopping app made for a midterm requirement. "
            "Buyers can browse products and place orders, and sellers can manage their own shop.",
        ],
        "highlights": [
            "Product categories, product details, cart, and checkout",
            "Orders, chat, and account screens",
            "Seller shop with add and edit product screens",
            "Built with Jetpack Compose and a navigation graph",
        ],
        "resume_title": "CropMart: Marketplace App (Android)",
        "resume_bullets": [
            "Developed an Android marketplace app in Kotlin with Jetpack Compose for a midterm "
            "requirement.",
            "Created product, cart, checkout, order, chat, and seller shop screens.",
        ],
        "links": [{"label": "Source code", "url": "https://github.com/aljaydequina/MidtermAndroid"}],
    },
    {
        "slug": "shoegame",
        "title": "ShoeGame",
        "year": "2025",
        "role": "Solo project",
        "summary": "A multi-page shoe store website, made as a final project for a web development subject.",
        "tags": ["HTML", "CSS", "JavaScript"],
        "image": None,
        "gallery": [],
        "overview": [
            "A static shoe store website with home, product, about, history, policy, and login pages.",
        ],
        "highlights": [
            "Six linked pages with a shared stylesheet",
            "Product page and a login page",
            "Interactive parts written in plain JavaScript",
        ],
        "resume_title": "ShoeGame: Shoe Store Website",
        "resume_bullets": [
            "Created a six-page shoe store website with HTML, CSS, and JavaScript as a final "
            "project for a web development subject.",
        ],
        "links": [{"label": "Source code", "url": "https://github.com/aljaydequina/ShoeGame"}],
    },
]

# Display order on the site and the CV: web projects first, since I'm applying for web roles.
PROJECT_ORDER = ["optiq", "moment-photo-booth", "shoegame", "babana", "cropmart"]
PROJECTS.sort(key=lambda p: PROJECT_ORDER.index(p["slug"]) if p["slug"] in PROJECT_ORDER else len(PROJECT_ORDER))

# ------------------------------------------------------------------- GitHub
# Your public profile and languages load automatically from this username.
GITHUB = {
    "username": "aljaydequina",
    "pinned": [],                    # repo names to show first, e.g. ["my-app", "portfolio"]
    "limit": 0,                      # repo cards in the GitHub section; 0 = none, since they're in Projects
}

CONTACT = {
    "email": "allandequina.ajd@gmail.com",
    "links": [
        # The GitHub link is added automatically from GITHUB["username"].
        {"label": "LinkedIn", "url": "https://www.linkedin.com/in/allan-jay-dequina-684991432"},
    ],
}
