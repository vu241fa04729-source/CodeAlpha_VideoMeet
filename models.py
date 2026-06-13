from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='profiles/', null=True, blank=True)

    def __str__(self):
        return self.name
class Meeting(models.Model):
    room_code = models.CharField(max_length=20)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
class JoinedMeeting(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    meeting = models.ForeignKey(
        Meeting,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.room_code