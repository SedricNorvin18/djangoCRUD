from django.urls import path
from . import views


urlpatterns=[
    path('', views.home, name='home'),
    path('create/', views.create_view, name='create'),
    path('create_stud/', views.create_student, name='create_student'),

    # ADD THIS LINE:
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
    
    # You'll likely want to add the update one now too:
    path('update/<int:id>/', views.update_view, name='update_student'),

]