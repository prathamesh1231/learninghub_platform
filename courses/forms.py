from django import forms
from .models import Course, Section, Lecture, Review

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'category', 'short_description', 'description', 'thumbnail',
                  'promo_video_url', 'price', 'discount_price', 'level', 'language',
                  'requirements', 'what_you_learn', 'status']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 6}),
            'requirements': forms.Textarea(attrs={'rows': 4}),
            'what_you_learn': forms.Textarea(attrs={'rows': 4}),
            'short_description': forms.Textarea(attrs={'rows': 2}),
        }

class SectionForm(forms.ModelForm):
    class Meta:
        model = Section
        fields = ['title', 'description']

class LectureForm(forms.ModelForm):
    class Meta:
        model = Lecture
        fields = ['title', 'content_type', 'video_url', 'content', 'duration_minutes', 'is_preview', 'resources']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 5}),
        }

class ReviewForm(forms.ModelForm):
    rating = forms.ChoiceField(choices=[(i, f'{i} Star{"s" if i > 1 else ""}') for i in range(1, 6)], widget=forms.RadioSelect)
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'comment': forms.Textarea(attrs={'rows': 4}),
        }
