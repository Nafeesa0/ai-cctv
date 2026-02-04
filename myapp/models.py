from django.db import models

# Create your models here.
class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    type=models.CharField(max_length=100)

class Department(models.Model):
    department_name=models.CharField(max_length=100)

class Course(models.Model):
    course_name=models.CharField(max_length=100)
    total_semester=models.CharField(max_length=100)
    DEPARTMENT=models.ForeignKey(Department,on_delete=models.CASCADE)

class Staff(models.Model):
    staff_name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    date_of_birth=models.DateField()
    DEPARTMENT=models.ForeignKey(Department,on_delete=models.CASCADE)
    upload_a_photo=models.CharField(max_length=500)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    houseno_name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)

class Student(models.Model):
    student_name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    date_of_birth=models.DateField()
    upload_a_photo=models.CharField(max_length=500)
    COURSE=models.ForeignKey(Course,on_delete=models.CASCADE)
    guardian_name=models.CharField(max_length=100)
    guardian_phone_number=models.CharField(max_length=100)
    guardian_email=models.CharField(max_length=100)
    house_name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    semester=models.CharField(max_length=100)
    # status=models.CharField(max_length=100,default="0")
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)

class Outpass(models.Model):
    STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE)
    date=models.DateField()
    from_time=models.CharField(max_length=100)
    to_time=models.CharField(max_length=100)
    app_status=models.CharField(max_length=100)
    check_status=models.CharField(max_length=100)

class Chat(models.Model):
    FROM_ID=models.ForeignKey(Login,on_delete=models.CASCADE,related_name="fname")
    TO_ID=models.ForeignKey(Login,on_delete=models.CASCADE,related_name="tname")
    message=models.CharField(max_length=100)
    date=models.DateField()

class Authority(models.Model):
    authority_name=models.CharField(max_length=100)
    upload_a_photo=models.CharField(max_length=500)
    house_name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    type=models.CharField(max_length=100,default=0)
    phone_number=models.CharField(max_length=100,default=0)
    email=models.CharField(max_length=100,default=0)
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)


class Complaint(models.Model):
    STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE)
    complaint=models.CharField(max_length=100)
    date=models.DateField()
    replay=models.CharField(max_length=100)
    status=models.CharField(max_length=100)

class Checkin_checkout(models.Model):
    STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE)
    date=models.DateField()
    time=models.CharField(max_length=100)
    type=models.CharField(max_length=100)
class Violence(models.Model):
    date=models.DateField()
    photo=models.CharField(max_length=500)
    time=models.CharField(max_length=100)


class Violencesub(models.Model):
    VIOLENCE=models.ForeignKey(Violence,on_delete=models.CASCADE)
    STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE)


