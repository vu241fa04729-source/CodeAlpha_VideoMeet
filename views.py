from django.shortcuts import render, redirect
from .models import User, Meeting, JoinedMeeting
import random

def home(request):
    return render(request, 'home.html')


def signup_page(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            return render(request, "signup.html", {
                "error": "Passwords do not match"
            })

        if User.objects.filter(email=email).exists():
            return render(request, "signup.html", {
                "error": "Email already exists"
            })

        User.objects.create(
            name=name,
            email=email,
            phone=phone,
            password=password
        )

        return redirect('/login/')

    return render(request, 'signup.html')


def login_page(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = User.objects.get(
                email=email,
                password=password
            )
            

            request.session['user_id'] = user.id

            return redirect('/dashboard/')

        except User.DoesNotExist:

            return render(request, 'login.html', {
                'error': 'Invalid Email or Password'
            })

    return render(request, 'login.html')


def dashboard(request):

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('/login/')

    user = User.objects.get(id=user_id)

    created_meetings = Meeting.objects.filter(
        created_by=user
    ).count()

    joined_meetings = JoinedMeeting.objects.filter(
        user=user
    ).count()

    total_meetings = created_meetings + joined_meetings

    return render(
        request,
        'dashboard.html',
        {
            'user': user,
            'total_meetings': total_meetings,
            'created_meetings': created_meetings,
            'joined_meetings': joined_meetings
        }
    )
def profile(request):

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('/login/')

    user = User.objects.get(id=user_id)

    return render(request, 'profile.html', {
        'user': user
    })
def edit_profile(request):

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('/login/')

    user = User.objects.get(id=user_id)

    if request.method == "POST":

        user.name = request.POST.get('name')
        user.email = request.POST.get('email')
        user.phone = request.POST.get('phone')

        if request.FILES.get('photo'):
            user.photo = request.FILES.get('photo')

        user.save()

        return redirect('/profile/')

    return render(request, 'edit_profile.html', {
        'user': user
    })
def create_meeting(request):

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('/login/')

    user = User.objects.get(id=user_id)

    room_code = str(random.randint(100000, 999999))

    Meeting.objects.create(
        room_code=room_code,
        created_by=user
    )

    return render(request, 'meeting_created.html', {
        'room_code': room_code
    })
def meeting_history(request):

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('/login/')

    user = User.objects.get(id=user_id)

    meetings = Meeting.objects.filter(
        created_by=user
    ).order_by('-id')

    return render(request,
                  'meeting_history.html',
                  {
                      'meetings': meetings
                  })
def delete_meeting(request, meeting_id):

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('/login/')

    meeting = Meeting.objects.get(id=meeting_id)

    meeting.delete()

    return redirect('/meeting-history/')
def join_meeting(request):

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('/login/')

    if request.method == "POST":

        room_code = request.POST.get("room_code")

        try:

            meeting = Meeting.objects.get(
                room_code=room_code
            )

            user = User.objects.get(
                id=user_id
            )

            JoinedMeeting.objects.create(
                user=user,
                meeting=meeting
            )

            request.session['room_code'] = room_code

            return redirect('/meeting-room/')

        except Meeting.DoesNotExist:

            return render(
                request,
                'join_meeting.html',
                {
                    'error': 'Invalid Room Code'
                }
            )

    return render(
        request,
        'join_meeting.html'
    )
def whiteboard(request):
    return render(request, 'whiteboard.html')
def meeting_room(request):

    room_code = request.session.get('room_code')

    user_id = request.session.get('user_id')

    user = User.objects.get(id=user_id)

    return render(
        request,
        'meeting_room.html',
        {
            'room_code': room_code,
            'user': user
        }
    )
def logout_page(request):
    request.session.flush()
    return redirect('/login/')