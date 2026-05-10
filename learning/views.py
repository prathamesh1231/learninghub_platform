from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils import timezone
from django.contrib import messages
from courses.models import Course, Enrollment, Lecture, LectureProgress, Section, Certificate
import uuid

@login_required
def learn(request, slug):
    course = get_object_or_404(Course, slug=slug)
    enrollment = get_object_or_404(Enrollment, student=request.user, course=course)
    
    lecture_id = request.GET.get('lecture')
    sections = course.sections.prefetch_related('lectures').all()
    
    # Find current lecture
    current_lecture = None
    if lecture_id:
        current_lecture = get_object_or_404(Lecture, id=lecture_id, section__course=course)
    else:
        for section in sections:
            if section.lectures.exists():
                current_lecture = section.lectures.first()
                break

    # Get progress for all lectures
    completed_ids = set(
        LectureProgress.objects.filter(enrollment=enrollment, completed=True)
        .values_list('lecture_id', flat=True)
    )
    
    progress = enrollment.progress_percentage()
    
    return render(request, 'learning/learn.html', {
        'course': course,
        'enrollment': enrollment,
        'sections': sections,
        'current_lecture': current_lecture,
        'completed_ids': completed_ids,
        'progress': progress,
    })

@login_required
def mark_complete(request, lecture_id):
    lecture = get_object_or_404(Lecture, id=lecture_id)
    enrollment = get_object_or_404(Enrollment, student=request.user, course=lecture.section.course)
    
    progress, created = LectureProgress.objects.get_or_create(enrollment=enrollment, lecture=lecture)
    progress.completed = True
    progress.completed_at = timezone.now()
    progress.save()
    
    # Check if course is complete
    total = Lecture.objects.filter(section__course=lecture.section.course).count()
    done = LectureProgress.objects.filter(enrollment=enrollment, completed=True).count()
    
    if total > 0 and done >= total and not enrollment.completed:
        enrollment.completed = True
        enrollment.completion_date = timezone.now()
        enrollment.save()
        # Issue certificate
        cert_id = str(uuid.uuid4())[:12].upper()
        Certificate.objects.get_or_create(enrollment=enrollment, defaults={'certificate_id': cert_id})
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'progress': enrollment.progress_percentage()})
    return redirect('course_learn', slug=lecture.section.course.slug)

@login_required
def certificate(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id, student=request.user)
    try:
        cert = enrollment.certificate
    except Certificate.DoesNotExist:
        messages.error(request, 'Certificate not available yet. Complete the course first.')
        return redirect('course_learn', slug=enrollment.course.slug)
    return render(request, 'learning/certificate.html', {'enrollment': enrollment, 'cert': cert})
