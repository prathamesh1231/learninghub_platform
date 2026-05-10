from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('courses/', views.course_list, name='course_list'),
    path('courses/create/', views.create_course, name='create_course'),
    path('courses/cart/', views.cart_view, name='cart'),
    path('courses/wishlist/', views.wishlist_view, name='wishlist'),
    path('courses/<slug:slug>/', views.course_detail, name='course_detail'),
    path('courses/<slug:slug>/enroll/', views.enroll_course, name='enroll_course'),
    path('courses/<slug:slug>/review/', views.add_review, name='add_review'),
    path('courses/<slug:slug>/wishlist/', views.toggle_wishlist, name='toggle_wishlist'),
    path('courses/<slug:slug>/cart/', views.toggle_cart, name='toggle_cart'),
    path('courses/<slug:slug>/manage/', views.manage_course, name='manage_course'),
    path('courses/<slug:slug>/section/add/', views.add_section, name='add_section'),
    path('section/<int:section_id>/lecture/add/', views.add_lecture, name='add_lecture'),
    path('category/<slug:slug>/', views.category_courses, name='category_courses'),
]
