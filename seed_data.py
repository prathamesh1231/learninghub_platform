import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learnhub.settings')
django.setup()

from users.models import CustomUser
from courses.models import Category, Course, Section, Lecture, Enrollment, Review

# Categories
categories = [
    ('Web Development', 'bi-code-slash', 'Build modern web apps from scratch'),
    ('Data Science', 'bi-bar-chart-line', 'Analyze data and build ML models'),
    ('Design', 'bi-palette', 'UI/UX and graphic design'),
    ('Business', 'bi-briefcase', 'Entrepreneurship and management'),
    ('Mobile Dev', 'bi-phone', 'iOS and Android development'),
    ('DevOps', 'bi-cloud-upload', 'CI/CD, Docker, Kubernetes'),
    ('Cybersecurity', 'bi-shield-lock', 'Ethical hacking and security'),
    ('AI & ML', 'bi-robot', 'Artificial intelligence and deep learning'),
]
cat_objs = {}
for name, icon, desc in categories:
    obj, _ = Category.objects.get_or_create(name=name, defaults={'icon': icon, 'description': desc})
    cat_objs[name] = obj
print("✅ Categories created")

# Users
admin = CustomUser.objects.filter(username='admin').first()
if not admin:
    admin = CustomUser.objects.create_superuser('admin', 'admin@learnhub.com', 'admin123')
    admin.role = 'admin'; admin.first_name = 'Admin'; admin.last_name = 'User'; admin.save()

instructors = []
instructor_data = [
    ('alice', 'alice@learnhub.com', 'Alice', 'Johnson', 'Full-stack developer with 10 years of experience. Passionate about teaching Python and Django.'),
    ('bob', 'bob@learnhub.com', 'Bob', 'Smith', 'Data scientist at a Fortune 500 company. Loves helping students break into data science.'),
    ('carol', 'carol@learnhub.com', 'Carol', 'Williams', 'UX designer and Figma expert. Helping designers level up their craft.'),
]
for uname, email, fn, ln, bio in instructor_data:
    u, created = CustomUser.objects.get_or_create(username=uname, defaults={
        'email': email, 'first_name': fn, 'last_name': ln,
        'role': 'instructor', 'bio': bio
    })
    if created:
        u.set_password('pass1234'); u.save()
    instructors.append(u)

students = []
student_data = [
    ('john', 'john@example.com', 'John', 'Doe'),
    ('jane', 'jane@example.com', 'Jane', 'Doe'),
    ('mike', 'mike@example.com', 'Mike', 'Chen'),
]
for uname, email, fn, ln in student_data:
    u, created = CustomUser.objects.get_or_create(username=uname, defaults={
        'email': email, 'first_name': fn, 'last_name': ln, 'role': 'student'
    })
    if created:
        u.set_password('pass1234'); u.save()
    students.append(u)
print("✅ Users created")

# Courses
courses_data = [
    {
        'title': 'The Complete Python Bootcamp',
        'instructor': instructors[0],
        'category': cat_objs['Web Development'],
        'short_description': 'Go from zero to hero in Python with projects, exercises, and real-world applications.',
        'description': 'This is the most comprehensive Python course on the platform. You will learn Python from scratch, build real projects, and gain the skills needed to land a job as a Python developer. We cover everything from variables and data types to OOP, decorators, file handling, and building web apps with Flask and Django.',
        'price': 1999, 'discount_price': 499, 'level': 'beginner',
        'what_you_learn': 'Write Python scripts\nBuild web apps with Django\nWork with databases\nUnderstand OOP concepts\nHandle files and exceptions\nDeploy apps to production',
        'requirements': 'No programming experience needed\nA computer with internet access\nWillingness to learn',
        'is_featured': True,
        'sections': [
            ('Getting Started', [
                ('Welcome & Course Overview', 'video', 'https://www.youtube.com/watch?v=rfscVS0vtbw', 5, True),
                ('Installing Python & VS Code', 'video', 'https://www.youtube.com/watch?v=rfscVS0vtbw', 8, True),
                ('Your First Python Program', 'video', 'https://www.youtube.com/watch?v=rfscVS0vtbw', 12, False),
            ]),
            ('Python Fundamentals', [
                ('Variables & Data Types', 'video', 'https://www.youtube.com/watch?v=rfscVS0vtbw', 15, False),
                ('Strings & String Methods', 'video', 'https://www.youtube.com/watch?v=rfscVS0vtbw', 18, False),
                ('Lists, Tuples & Dictionaries', 'video', 'https://www.youtube.com/watch?v=rfscVS0vtbw', 22, False),
                ('Fundamentals Quiz', 'quiz', '', 10, False),
            ]),
            ('Object-Oriented Programming', [
                ('Classes & Objects', 'video', 'https://www.youtube.com/watch?v=rfscVS0vtbw', 20, False),
                ('Inheritance & Polymorphism', 'video', 'https://www.youtube.com/watch?v=rfscVS0vtbw', 25, False),
                ('OOP Project: Build a Bank System', 'assignment', '', 60, False),
            ]),
        ]
    },
    {
        'title': 'Django Web Development Masterclass',
        'instructor': instructors[0],
        'category': cat_objs['Web Development'],
        'short_description': 'Build full-featured web applications with Django — from basics to deployment.',
        'description': 'Master Django, the most popular Python web framework. This course takes you from zero to building production-ready web applications. You will learn models, views, templates, REST APIs, authentication, deployment, and much more.',
        'price': 2499, 'discount_price': 799, 'level': 'intermediate',
        'what_you_learn': 'Build full-stack web apps\nDesign database models\nCreate REST APIs\nImplement authentication\nDeploy to cloud platforms\nWrite clean, maintainable code',
        'requirements': 'Basic Python knowledge\nUnderstanding of HTML/CSS\nFamiliarity with databases',
        'is_featured': True,
        'sections': [
            ('Django Basics', [
                ('Introduction to Django', 'video', 'https://www.youtube.com/watch?v=F5mRW0jo-U4', 10, True),
                ('Project Structure & Settings', 'video', 'https://www.youtube.com/watch?v=F5mRW0jo-U4', 14, False),
                ('URLs, Views & Templates', 'video', 'https://www.youtube.com/watch?v=F5mRW0jo-U4', 20, False),
            ]),
            ('Models & Database', [
                ('Django ORM Deep Dive', 'video', 'https://www.youtube.com/watch?v=F5mRW0jo-U4', 25, False),
                ('Migrations & Relationships', 'video', 'https://www.youtube.com/watch?v=F5mRW0jo-U4', 18, False),
                ('Admin Panel Customization', 'video', 'https://www.youtube.com/watch?v=F5mRW0jo-U4', 15, False),
            ]),
            ('Authentication & Deployment', [
                ('User Auth with Django', 'video', 'https://www.youtube.com/watch?v=F5mRW0jo-U4', 22, False),
                ('Deploying to Railway', 'video', 'https://www.youtube.com/watch?v=F5mRW0jo-U4', 30, False),
            ]),
        ]
    },
    {
        'title': 'Data Science with Python & Pandas',
        'instructor': instructors[1],
        'category': cat_objs['Data Science'],
        'short_description': 'Master data analysis, visualization, and machine learning with Python.',
        'description': 'Learn data science from scratch. This hands-on course covers the entire data science workflow: data collection, cleaning, exploration, visualization, and building machine learning models using scikit-learn.',
        'price': 2999, 'discount_price': 899, 'level': 'beginner',
        'what_you_learn': 'Analyze data with Pandas\nVisualize data with Matplotlib & Seaborn\nBuild ML models with Scikit-learn\nWork with real datasets\nPerform statistical analysis\nPresent insights effectively',
        'requirements': 'Basic Python knowledge\nHigh school math\nA curious mindset',
        'is_featured': True,
        'sections': [
            ('Python for Data Science', [
                ('NumPy Fundamentals', 'video', 'https://www.youtube.com/watch?v=QUT1VHiLmmI', 20, True),
                ('Pandas DataFrames', 'video', 'https://www.youtube.com/watch?v=QUT1VHiLmmI', 28, False),
                ('Data Cleaning Techniques', 'video', 'https://www.youtube.com/watch?v=QUT1VHiLmmI', 25, False),
            ]),
            ('Data Visualization', [
                ('Matplotlib Basics', 'video', 'https://www.youtube.com/watch?v=QUT1VHiLmmI', 18, False),
                ('Advanced Seaborn Plots', 'video', 'https://www.youtube.com/watch?v=QUT1VHiLmmI', 22, False),
                ('Interactive Charts with Plotly', 'video', 'https://www.youtube.com/watch?v=QUT1VHiLmmI', 20, False),
            ]),
        ]
    },
    {
        'title': 'UI/UX Design with Figma',
        'instructor': instructors[2],
        'category': cat_objs['Design'],
        'short_description': 'Design beautiful, user-centered interfaces with Figma from scratch.',
        'description': 'This course covers everything you need to become a professional UI/UX designer using Figma. From wireframing to high-fidelity prototypes, you will learn design principles, user research methods, and how to create compelling user experiences.',
        'price': 1799, 'discount_price': 599, 'level': 'beginner',
        'what_you_learn': 'Master Figma interface\nCreate wireframes & prototypes\nApply design principles\nConduct user research\nBuild design systems\nPresent designs to stakeholders',
        'requirements': 'No design experience needed\nFree Figma account\nCreative mindset',
        'is_featured': False,
        'sections': [
            ('Figma Fundamentals', [
                ('Figma Interface Tour', 'video', 'https://www.youtube.com/watch?v=FTFaQWZBqQ8', 12, True),
                ('Frames, Shapes & Text', 'video', 'https://www.youtube.com/watch?v=FTFaQWZBqQ8', 18, True),
                ('Components & Variants', 'video', 'https://www.youtube.com/watch?v=FTFaQWZBqQ8', 22, False),
            ]),
            ('Design Principles', [
                ('Color Theory & Typography', 'video', 'https://www.youtube.com/watch?v=FTFaQWZBqQ8', 20, False),
                ('Grid & Layout Systems', 'video', 'https://www.youtube.com/watch?v=FTFaQWZBqQ8', 16, False),
                ('Accessibility in Design', 'article', '', 0, False),
            ]),
        ]
    },
    {
        'title': 'Machine Learning A-Z with Python',
        'instructor': instructors[1],
        'category': cat_objs['AI & ML'],
        'short_description': 'Hands-on machine learning course — from linear regression to neural networks.',
        'description': 'This comprehensive machine learning course covers supervised, unsupervised, and reinforcement learning algorithms. Built around practical projects using real-world datasets.',
        'price': 3499, 'discount_price': 999, 'level': 'intermediate',
        'what_you_learn': 'Understand ML algorithms\nBuild regression & classification models\nWork with neural networks\nDeploy ML models to production\nHandle imbalanced datasets\nEvaluate model performance',
        'requirements': 'Python basics\nBasic math (linear algebra, statistics)\nData Science fundamentals (helpful)',
        'is_featured': True,
        'sections': [
            ('Supervised Learning', [
                ('Linear & Logistic Regression', 'video', 'https://www.youtube.com/watch?v=7eh4d6sabA0', 25, True),
                ('Decision Trees & Random Forests', 'video', 'https://www.youtube.com/watch?v=7eh4d6sabA0', 28, False),
                ('Support Vector Machines', 'video', 'https://www.youtube.com/watch?v=7eh4d6sabA0', 22, False),
            ]),
            ('Deep Learning', [
                ('Neural Network Basics', 'video', 'https://www.youtube.com/watch?v=7eh4d6sabA0', 30, False),
                ('Build a CNN with PyTorch', 'video', 'https://www.youtube.com/watch?v=7eh4d6sabA0', 35, False),
            ]),
        ]
    },
    {
        'title': 'React.js Complete Guide 2024',
        'instructor': instructors[0],
        'category': cat_objs['Web Development'],
        'short_description': 'Build modern, reactive UIs with React, Hooks, Redux, and Next.js.',
        'description': 'Master React from the ground up. This course covers functional components, hooks, state management with Redux Toolkit, routing, API integration, and building production apps with Next.js.',
        'price': 2199, 'discount_price': 699, 'level': 'intermediate',
        'what_you_learn': 'Master React hooks\nManage state with Redux Toolkit\nBuild SPAs with React Router\nIntegrate REST APIs\nOptimize React performance\nBuild full-stack apps with Next.js',
        'requirements': 'HTML, CSS, JavaScript basics\nES6+ knowledge recommended',
        'is_featured': False,
        'sections': [
            ('React Fundamentals', [
                ('JSX & Components', 'video', 'https://www.youtube.com/watch?v=w7ejDZ8SWv8', 15, True),
                ('Props & State', 'video', 'https://www.youtube.com/watch?v=w7ejDZ8SWv8', 20, False),
                ('useEffect & useRef', 'video', 'https://www.youtube.com/watch?v=w7ejDZ8SWv8', 22, False),
            ]),
            ('Advanced React', [
                ('Context API & useReducer', 'video', 'https://www.youtube.com/watch?v=w7ejDZ8SWv8', 25, False),
                ('Redux Toolkit', 'video', 'https://www.youtube.com/watch?v=w7ejDZ8SWv8', 30, False),
                ('Performance Optimization', 'video', 'https://www.youtube.com/watch?v=w7ejDZ8SWv8', 18, False),
            ]),
        ]
    },
    {
        'title': 'Cybersecurity Fundamentals',
        'instructor': instructors[1],
        'category': cat_objs['Cybersecurity'],
        'short_description': 'Learn ethical hacking, network security, and how to protect systems.',
        'description': 'A beginner-friendly course that covers the core concepts of cybersecurity — from networking basics and common attacks to ethical hacking techniques and defense strategies.',
        'price': 0, 'discount_price': None, 'level': 'beginner',
        'what_you_learn': 'Understand cyber threats\nLearn ethical hacking basics\nSecure networks and systems\nUse security tools like Nmap and Wireshark\nUnderstand cryptography\nPractice on real labs',
        'requirements': 'Basic computer knowledge\nInterest in security\nNo prior hacking experience needed',
        'is_featured': False,
        'sections': [
            ('Security Basics', [
                ('CIA Triad & Threat Landscape', 'video', 'https://www.youtube.com/watch?v=3Kq1MIfTWCE', 12, True),
                ('Networking for Hackers', 'video', 'https://www.youtube.com/watch?v=3Kq1MIfTWCE', 20, True),
                ('Common Attack Vectors', 'video', 'https://www.youtube.com/watch?v=3Kq1MIfTWCE', 18, False),
            ]),
        ]
    },
    {
        'title': 'DevOps with Docker & Kubernetes',
        'instructor': instructors[0],
        'category': cat_objs['DevOps'],
        'short_description': 'Containerize applications with Docker and orchestrate them with Kubernetes.',
        'description': 'Learn modern DevOps practices. This course covers Docker from the ground up, building images, docker-compose, and then moves into Kubernetes — pods, deployments, services, ingress, and CI/CD pipelines.',
        'price': 2799, 'discount_price': 899, 'level': 'advanced',
        'what_you_learn': 'Master Docker containers\nWrite Docker Compose files\nDeploy with Kubernetes\nSet up CI/CD pipelines\nMonitor with Prometheus & Grafana\nManage secrets and configs',
        'requirements': 'Linux command line basics\nSome programming experience\nUnderstanding of web servers',
        'is_featured': False,
        'sections': [
            ('Docker Deep Dive', [
                ('Containers vs VMs', 'video', 'https://www.youtube.com/watch?v=pTFZFxd5hSI', 10, True),
                ('Building Docker Images', 'video', 'https://www.youtube.com/watch?v=pTFZFxd5hSI', 22, False),
                ('Docker Compose', 'video', 'https://www.youtube.com/watch?v=pTFZFxd5hSI', 25, False),
            ]),
            ('Kubernetes', [
                ('K8s Architecture', 'video', 'https://www.youtube.com/watch?v=pTFZFxd5hSI', 20, False),
                ('Pods, Deployments & Services', 'video', 'https://www.youtube.com/watch?v=pTFZFxd5hSI', 28, False),
                ('Helm Charts', 'video', 'https://www.youtube.com/watch?v=pTFZFxd5hSI', 22, False),
            ]),
        ]
    },
]

course_objs = []
for cd in courses_data:
    sections_data = cd.pop('sections')
    course, created = Course.objects.get_or_create(
        title=cd['title'],
        defaults={**cd, 'status': 'published'}
    )
    if created:
        for i, (sec_title, lectures) in enumerate(sections_data):
            section = Section.objects.create(course=course, title=sec_title, order=i+1)
            for j, (lec_title, lec_type, url, dur, preview) in enumerate(lectures):
                Lecture.objects.create(
                    section=section, title=lec_title, content_type=lec_type,
                    video_url=url, duration_minutes=dur, is_preview=preview, order=j+1
                )
    course_objs.append(course)
print(f"✅ {len(course_objs)} courses created")

# Enrollments
enrollments = [
    (students[0], course_objs[0]),
    (students[0], course_objs[2]),
    (students[1], course_objs[0]),
    (students[1], course_objs[3]),
    (students[1], course_objs[5]),
    (students[2], course_objs[1]),
    (students[2], course_objs[4]),
    (students[2], course_objs[6]),
]
for student, course in enrollments:
    Enrollment.objects.get_or_create(student=student, course=course, defaults={'paid_amount': course.effective_price})
print("✅ Enrollments created")

# Reviews
reviews = [
    (students[0], course_objs[0], 5, "Absolutely amazing course! Alice explains everything so clearly. I went from zero Python knowledge to building my own web app. Highly recommend!"),
    (students[1], course_objs[0], 4, "Great content and well structured. Some sections could be a bit more detailed but overall a fantastic learning experience."),
    (students[0], course_objs[2], 5, "Bob is an incredible instructor. The pandas section alone is worth the price. I'm now confident working with large datasets."),
    (students[1], course_objs[3], 5, "Carol is so talented and her teaching style is perfect. The Figma course is hands down the best design course I've taken."),
    (students[2], course_objs[1], 4, "Really solid Django course. The deployment section was especially helpful. Would love more content on REST APIs."),
    (students[2], course_objs[4], 5, "Mind-blowing content. The neural network sections are challenging but Bob explains everything step by step. Totally worth it!"),
]
for student, course, rating, comment in reviews:
    Review.objects.get_or_create(student=student, course=course, defaults={'rating': rating, 'comment': comment})
print("✅ Reviews created")

print("\n🎉 Demo data seeded successfully!")
print("\n👤 Login credentials:")
print("  Admin:      admin / admin123")
print("  Instructor: alice / pass1234")
print("  Instructor: bob   / pass1234")
print("  Instructor: carol / pass1234")
print("  Student:    john  / pass1234")
print("  Student:    jane  / pass1234")
print("  Student:    mike  / pass1234")
