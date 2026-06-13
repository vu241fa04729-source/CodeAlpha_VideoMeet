from django.urls import path
from .views import home, login_page, signup_page, dashboard, profile, edit_profile, create_meeting, join_meeting, meeting_history, delete_meeting, whiteboard, meeting_room, logout_page

urlpatterns = [
    path('', home, name='home'),
    path('login/', login_page, name='login'),
    path('signup/', signup_page, name='signup'),
    path('dashboard/', dashboard, name='dashboard'),
    path('profile/', profile, name='profile'),
    path('edit-profile/', edit_profile, name='edit_profile'),
    path('create-meeting/', create_meeting, name='create_meeting'),
    path('join-meeting/', join_meeting, name='join_meeting'),
    path('meeting-history/', meeting_history, name='meeting_history'),
    path('whiteboard/', whiteboard, name='whiteboard'),
    path('meeting-room/', meeting_room, name='meeting_room'),
    path(
    'delete-meeting/<int:meeting_id>/',
    delete_meeting,
    name='delete_meeting'
),
    path('logout/', logout_page, name='logout'),
]