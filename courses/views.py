from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Avg
from .models import Course, Category, Enrollment, Review, WishList, Cart, Section, Lecture
from .forms import CourseForm, SectionForm, LectureForm, ReviewForm

def home(request):
    featured_courses = Course.objects.filter(status='published', is_featured=True)[:8]
    popular_courses = Course.objects.filter(status='published').order_by('-created_at')[:8]
    categories = Category.objects.all()
    total_students = Enrollment.objects.values('student').distinct().count()
    total_courses = Course.objects.filter(status='published').count()
    return render(request, 'courses/home.html', {
        'featured_courses': featured_courses,
        'popular_courses': popular_courses,
        'categories': categories,
        'total_students': total_students,
        'total_courses': total_courses,
    })

def course_list(request):
    courses = Course.objects.filter(status='published')
    query = request.GET.get('q', '')
    category_slug = request.GET.get('category', '')
    level = request.GET.get('level', '')
    price_filter = request.GET.get('price', '')
    sort = request.GET.get('sort', '-created_at')

    if query:
        courses = courses.filter(Q(title__icontains=query) | Q(description__icontains=query))
    if category_slug:
        courses = courses.filter(category__slug=category_slug)
    if level:
        courses = courses.filter(level=level)
    if price_filter == 'free':
        courses = courses.filter(price=0)
    elif price_filter == 'paid':
        courses = courses.filter(price__gt=0)

    if sort == 'price_low':
        courses = courses.order_by('price')
    elif sort == 'price_high':
        courses = courses.order_by('-price')
    elif sort == 'popular':
        courses = courses.order_by('-created_at')
    else:
        courses = courses.order_by(sort)

    categories = Category.objects.all()
    return render(request, 'courses/course_list.html', {
        'courses': courses,
        'categories': categories,
        'query': query,
        'selected_category': category_slug,
        'selected_level': level,
        'sort': sort,
    })

def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug, status='published')
    sections = course.sections.prefetch_related('lectures').all()
    reviews = course.reviews.select_related('student').order_by('-created_at')
    
    is_enrolled = False
    in_wishlist = False
    in_cart = False
    user_review = None

    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(student=request.user, course=course).exists()
        in_wishlist = WishList.objects.filter(user=request.user, course=course).exists()
        in_cart = Cart.objects.filter(user=request.user, course=course).exists()
        try:
            user_review = Review.objects.get(student=request.user, course=course)
        except Review.DoesNotExist:
            pass

    review_form = ReviewForm()
    
    return render(request, 'courses/course_detail.html', {
        'course': course,
        'sections': sections,
        'reviews': reviews,
        'is_enrolled': is_enrolled,
        'in_wishlist': in_wishlist,
        'in_cart': in_cart,
        'user_review': user_review,
        'review_form': review_form,
    })

@login_required
def enroll_course(request, slug):
    course = get_object_or_404(Course, slug=slug, status='published')
    if not Enrollment.objects.filter(student=request.user, course=course).exists():
        Enrollment.objects.create(student=request.user, course=course, paid_amount=course.effective_price)
        messages.success(request, f'You are now enrolled in "{course.title}"!')
    return redirect('course_learn', slug=slug)

@login_required
def add_review(request, slug):
    course = get_object_or_404(Course, slug=slug)
    if request.method == 'POST':
        if not Enrollment.objects.filter(student=request.user, course=course).exists():
            messages.error(request, 'You must be enrolled to review this course.')
            return redirect('course_detail', slug=slug)
        form = ReviewForm(request.POST)
        if form.is_valid():
            review, created = Review.objects.update_or_create(
                student=request.user, course=course,
                defaults={'rating': form.cleaned_data['rating'], 'comment': form.cleaned_data['comment']}
            )
            messages.success(request, 'Your review has been submitted!')
    return redirect('course_detail', slug=slug)

@login_required
def toggle_wishlist(request, slug):
    course = get_object_or_404(Course, slug=slug)
    obj, created = WishList.objects.get_or_create(user=request.user, course=course)
    if not created:
        obj.delete()
        messages.info(request, 'Removed from wishlist.')
    else:
        messages.success(request, 'Added to wishlist!')
    return redirect('course_detail', slug=slug)

@login_required
def toggle_cart(request, slug):
    course = get_object_or_404(Course, slug=slug)
    obj, created = Cart.objects.get_or_create(user=request.user, course=course)
    if not created:
        obj.delete()
    return redirect(request.META.get('HTTP_REFERER', 'course_detail'))

@login_required
def cart_view(request):
    cart_items = Cart.objects.filter(user=request.user).select_related('course')
    total = sum(item.course.effective_price for item in cart_items)
    return render(request, 'courses/cart.html', {'cart_items': cart_items, 'total': total})

@login_required
def wishlist_view(request):
    wishlist = WishList.objects.filter(user=request.user).select_related('course')
    return render(request, 'courses/wishlist.html', {'wishlist': wishlist})

@login_required
def create_course(request):
    if not request.user.is_instructor():
        messages.error(request, 'Only instructors can create courses.')
        return redirect('home')
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.instructor = request.user
            course.save()
            messages.success(request, f'Course "{course.title}" created!')
            return redirect('manage_course', slug=course.slug)
    else:
        form = CourseForm()
    return render(request, 'courses/create_course.html', {'form': form})

@login_required
def manage_course(request, slug):
    course = get_object_or_404(Course, slug=slug, instructor=request.user)
    sections = course.sections.prefetch_related('lectures').all()
    section_form = SectionForm()
    lecture_form = LectureForm()
    return render(request, 'courses/manage_course.html', {
        'course': course,
        'sections': sections,
        'section_form': section_form,
        'lecture_form': lecture_form,
    })

@login_required
def add_section(request, slug):
    course = get_object_or_404(Course, slug=slug, instructor=request.user)
    if request.method == 'POST':
        form = SectionForm(request.POST)
        if form.is_valid():
            section = form.save(commit=False)
            section.course = course
            section.order = course.sections.count() + 1
            section.save()
            messages.success(request, 'Section added!')
    return redirect('manage_course', slug=slug)

@login_required
def add_lecture(request, section_id):
    section = get_object_or_404(Section, id=section_id, course__instructor=request.user)
    if request.method == 'POST':
        form = LectureForm(request.POST)
        if form.is_valid():
            lecture = form.save(commit=False)
            lecture.section = section
            lecture.order = section.lectures.count() + 1
            lecture.save()
            messages.success(request, 'Lecture added!')
    return redirect('manage_course', slug=section.course.slug)

def category_courses(request, slug):
    category = get_object_or_404(Category, slug=slug)
    courses = Course.objects.filter(category=category, status='published')
    return render(request, 'courses/category_courses.html', {'category': category, 'courses': courses})
