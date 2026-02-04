from datetime import datetime

from django.core.files.storage import FileSystemStorage
from django.core.mail import send_mail
from django.db.models import Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

# Create your views here.
from AI_CCTV import settings
from myapp.models import *


def login(request):
    return render(request,'loginnew.html')

def login_post(request):
    username=request.POST['textfield']
    password=request.POST['textfield2']
    l1=Login.objects.filter(username=username,password=password)
    if l1.exists():
        lg = Login.objects.get(username=username, password=password)
        request.session['lid']=lg.id
        if lg.type == 'admin':
            return HttpResponse('''<script>alert("successfully login");window.location='/myapp/adminhome/'</script>''')
        elif lg.type=='authority':
            return HttpResponse(
                '''<script>alert("successfully login");window.location='/myapp/new_authority/'</script>''')

        else:
            return HttpResponse('''<script>alert("invalid username or password");window.location='/myapp/login/'</script>''')
    else:
        return HttpResponse(
            '''<script>alert("invalid username or password");window.location='/myapp/login/'</script>''')






def adminhome(request):
    if request.session['lid']=='':
        return HttpResponse(
            '''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        return render(request,'admin/homeindex.html')



def admin_change_password(request):
    if request.session['lid']=='':
        return HttpResponse(
            '''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        return render(request,'admin/change_password.html')

def admin_change_password_post(request):
    if request.session['lid']=='':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        current_password=request.POST['textfield']
        new_password=request.POST['textfield2']
        confirm_password=request.POST['textfield3']
        cp=Login.objects.filter(password=current_password,id=request.session['lid'])
        if cp.exists():
            if new_password==confirm_password:
                cp1= Login.objects.filter(password=current_password, id=request.session['lid']).update(password=confirm_password)
                return HttpResponse('''<script>alert('Successfully changed');window.location="/myapp/login/"</script>''')
            else:
                return HttpResponse('''<script>alert('incorrect password');window.location="/myapp/admin_change_password/"</script>''')



def admin_add_dept(request):
    if request.session['lid']=='':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        return render(request,'admin/add_dept.html')

def admin_add_dept_post(request):
    if request.session['lid']=='':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        department_name=request.POST['textfield']
        dobj=Department()
        dobj.department_name=department_name
        dobj.save()
        return HttpResponse('''<script>alert('Successfully Added');window.location="/myapp/admin_add_dept/"</script>''')

def admin_view_department(request):
    if request.session['lid']=='':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        vdobj=Department.objects.all()
        return render(request,'admin/view_department.html',{'data':vdobj})

def admin_view_department_post(request):
    if request.session['lid']=='':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        search=request.POST['textfield']
        vdobj = Department.objects.filter(department_name__icontains=search)
        return render(request, 'admin/view_department.html', {'data': vdobj})


def admin_course_management(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        res=Department.objects.all()
        return render(request,'admin/course_management.html',{'data':res})

def admin_course_management_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        department_name=request.POST['select']
        course_name=request.POST['textfield2']
        total_semester=request.POST['textfield']
        cobj=Course()
        cobj.course_name=course_name
        cobj.total_semester=total_semester
        d=Department.objects.get(id=department_name)
        cobj.DEPARTMENT=d
        cobj.save()
        return HttpResponse('''<script>alert('Successfully Added');window.location="/myapp/admin_course_management/"</script>''')


def admin_view_course_management(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        vcobj=Course.objects.all()
        return render(request,'admin/view_course.html',{'data':vcobj})


def admin_view_course_management_post(request):
    if 'lid' not in request.session or request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    # sem = request.POST['sem']
    search = request.POST['textfield']
    vcobj = Course.objects.filter(course_name__icontains=search)

    return render(request, 'admin/view_course.html', {'data': vcobj})

def admin_staff_management(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        res = Department.objects.all()
        return render(request,'admin/staff_management.html',{'data':res})

def admin_staff_management_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        upload_a_photo=request.FILES['fileField']

        s=datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
        fs=FileSystemStorage()
        fn=fs.save(s,upload_a_photo)
        path=fs.url(s)

        department_name=request.POST['department']
        staff_name=request.POST['textfield2']
        gender=request.POST['RadioGroup1']
        dob=request.POST['textfield3']
        email=request.POST['textfield4']
        phone_number=request.POST['textfield5']
        house_name_or_number=request.POST['textarea']
        place=request.POST['textfield6']
        city=request.POST['textfield7']
        state=request.POST['select']
        staff=request.POST['staff']

        lobj=Login()
        lobj.username=email
        lobj.password=phone_number
        lobj.type=staff
        lobj.save()


        sobj=Staff()
        d = Department.objects.get(id=department_name)
        sobj.DEPARTMENT = d
        sobj.staff_name=staff_name
        sobj.gender=gender
        sobj.date_of_birth=dob
        sobj.upload_a_photo=path
        sobj.phone=phone_number
        sobj.email=email
        sobj.houseno_name=house_name_or_number
        sobj.place=place
        sobj.city=city
        sobj.state=state
        sobj.LOGIN=lobj
        sobj.save()
        return HttpResponse('''<script>alert('Successfully Added');window.location="/myapp/admin_staff_management/"</script>''')

def admin_view_staff(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        vsobj=Staff.objects.all()
        return render(request,'admin/view_staff.html',{'data':vsobj})

def admin_view_staff_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        search=request.POST['textfield']
        vsobj = Staff.objects.filter(staff_name__icontains=search)
        return render(request, 'admin/view_staff.html', {'data': vsobj})


def admin_student_management(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        import datetime
        dty = datetime.date.today()
        dt1 = str(dty.year - 18) + "-" + str(dty.month) + "-" + str(dty.day)
        cobj=Course.objects.all()
        return render(request,'admin/student_management.html',{'data':cobj,'dt1':dt1})

def admin_student_management_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        from datetime import datetime
        s = datetime.now().strftime("%Y%m%d-%H%M%S") + ".jpg"
        upload_photo=request.FILES['fileField']
        fs = FileSystemStorage()
        fn = fs.save(s, upload_photo)
        path = fs.url(s)
        name=request.POST['textfield']
        gender=request.POST['RadioGroup1']
        dob=request.POST['textfield2']
        course_name=request.POST['textfield3']
        cc=Course.objects.get(pk=course_name)
        semester=request.POST['textfield4']
        guardian_name=request.POST['textfield5']
        guardian_phone_number=request.POST['textfield6']
        guardian_email=request.POST['textfield7']
        house_name=request.POST['textfield8']
        place=request.POST['textfield9']
        city=request.POST['textfield10']
        state=request.POST['select']


        import random
        password=random.randint(0000,9999)
        lobj = Login()
        lobj.username = guardian_email
        lobj.password = password
        lobj.type = "parent"
        lobj.save()

        sobj=Student()
        sobj.student_name=name
        sobj.gender=gender
        sobj.date_of_birth=dob
        sobj.upload_a_photo=path
        sobj.COURSE=cc
        sobj.guardian_name=guardian_name
        sobj.guardian_phone_number=guardian_phone_number
        sobj.guardian_email=guardian_email
        sobj.house_name=house_name
        sobj.place=place
        sobj.city=city
        sobj.state=state
        # sobj.status='pending'
        sobj.semester=semester
        sobj.LOGIN=lobj
        sobj.save()
        return HttpResponse('''<script>alert('Successfully Added');window.location="/myapp/admin_student_management/"</script>''')

def admin_view_student(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        vstobj=Student.objects.all()
        c=Course.objects.all()
        return render(request,'admin/view_student.html',{'data':vstobj,'c':c})

def admin_view_student_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        c=Course.objects.all()

        student=request.POST['textfield']
        course=request.POST['course']
        if course == "":
            vstobj = Student.objects.filter(student_name__icontains=student)
        if student == "":
            vstobj = Student.objects.filter(COURSE_id=course)
        else:
            vstobj = Student.objects.filter(Q(student_name__icontains=student)|Q(COURSE_id=course))

        return render(request, 'admin/view_student.html', {'data': vstobj,'c':c})


def admineditstudent(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert('You Are Logout!!!');window.location='/myapp/login/'</script>''')
    data=Student.objects.get(id=id)
    dat=Course.objects.all()
    import datetime
    dty = datetime.date.today()
    dt1 = str(dty.year - 18) + "-" + str(dty.month) + "-" + str(dty.day)
    return render(request,'admin/edit_student_management.html',{'data':data,'dt':dat,'dt1':dt1})

def admineditstudent_POST(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert('You Are Logout!!!');window.location='/myapp/login/'</script>''')
    name = request.POST['textfield']
    gender = request.POST['RadioGroup1']
    dob = request.POST['textfield2']
    course_name = request.POST['textfield3']
    cc = Course.objects.get(pk=course_name)
    semester = request.POST['textfield4']
    guardian_name = request.POST['textfield5']
    guardian_phone_number = request.POST['textfield6']
    guardian_email = request.POST['textfield7']
    house_name = request.POST['textfield8']
    place = request.POST['textfield9']
    city = request.POST['textfield10']
    state = request.POST['select']
    id=request.POST['id']

    sobj = Student.objects.get(id=id)


    if 'fileField' in request.FILES:
        photo = request.FILES['fileField']

        from datetime import datetime
        date = datetime.now().strftime('Y%m%d-%H%M%S') + ".jpg"
        fs = FileSystemStorage()
        fs.save(date, photo)
        path = fs.url(date)
        sobj.upload_a_photo = path

        sobj.save()
    sobj.student_name = name
    sobj.gender = gender
    sobj.date_of_birth = dob
    sobj.COURSE = cc
    sobj.guardian_name = guardian_name
    sobj.guardian_phone_number = guardian_phone_number
    sobj.guardian_email = guardian_email
    sobj.house_name = house_name
    sobj.place = place
    sobj.city = city
    sobj.state = state
    # sobj.status='pending'
    sobj.semester = semester

    sobj.save()
    return HttpResponse('''<script>alert('student updated');window.location='/myapp/admin_view_student/'</script>''')


def admindeletestudent(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert('You Are Logout!!!');window.location='/myapp/login/'</script>''')
    data=Student.objects.get(id=id)
    data.delete()
    return HttpResponse('''<script>alert('Successfully deleted');window.location='/myapp/admin_view_student/'</script>''')









def admin_authority_management(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        return render(request,'admin/authority_management.html')

def admin_authority_management_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        upload_a_photo=request.FILES['fileField']
        from datetime import datetime
        s = datetime.now().strftime("%Y%m%d-%H%M%S") + ".jpg"
        fs = FileSystemStorage()
        fn = fs.save(s, upload_a_photo)
        path = fs.url(s)

        name=request.POST['textfield']
        house_name=request.POST['textarea']
        place=request.POST['textfield2']
        city=request.POST['textfield3']
        state=request.POST['select']
        type=request.POST['type']
        email=request.POST['email']
        phone=request.POST['phone']
        import random
        password=random.randint(0000,9999)


        lobj = Login()
        lobj.username=email
        lobj.password=password
        lobj.type=type
        lobj.save()

        aobj=Authority()
        aobj.authority_name=name
        aobj.house_name=house_name
        aobj.upload_a_photo=path
        aobj.place=place
        aobj.city=city
        aobj.state=state
        aobj.email=email
        aobj.phone_number=phone
        aobj.LOGIN=lobj
        aobj.type=type
        aobj.save()

        return HttpResponse('''<script>alert('Successfully Added');window.location="/myapp/admin_student_management/"</script>''')



def admin_view_authority(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        vaobj = Authority.objects.all()
        return render(request,'admin/view_authority.html',{'data':vaobj})

def admin_view_authority_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        search=request.POST['textfield']
        vaobj = Authority.objects.filter(authority_name__icontains=search)
        return render(request, 'admin/view_authority.html', {'data': vaobj})


def admin_view_checkinorout(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        viobj=Checkin_checkout.objects.all()
        return render(request,'admin/view_checkinorout_report.html',{'data':viobj})

def admin_view_checkinorout_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        from_time=request.POST['textfield1']
        to_time=request.POST['textfield2']
        viobj = Checkin_checkout.objects.filter(date__range=[from_time,to_time])
        return render(request, 'admin/view_checkinorout_report.html', {'data': viobj})


def admin_view_late_come_report(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        res=Checkin_checkout.objects.exclude(time='9.30')
        return render(request,'admin/view_late_come_report.html',{"data":res})

def admin_view_late_come_report_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        late_come=request.POST['textfield']
        res = Checkin_checkout.objects.filter(STUDENT__student_name__icontains=late_come)

        return render(request, 'admin/view_late_come_report.html', {"data": res})

def admin_view_outpass_request(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        voobj=Outpass.objects.filter(check_status='requested')
        return render(request,'admin/view_outpass_request.html',{'data':voobj})

def admin_view_outpass_request_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        from_time=request.POST['textfield1']
        to_time=request.POST['textfield2']
        voobj = Outpass.objects.filter(check_status='requested',date__range=[from_time,to_time])
        return render(request, 'admin/view_outpass_request.html', {'data': voobj})


def admin_view_violence_report(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        vvobj=Violence.objects.all()
        return render(request,'admin/view_violence_report.html',{'data':vvobj})

def admin_view_violence_report_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        return HttpResponse('view')


def delete_dept(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        res=Department.objects.filter(id=id)
        res.delete()
        return HttpResponse('''<script>alert('Deleted');window.location="/myapp/admin_view_department/"</script>''')
def delete_course(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        res=Course.objects.filter(id=id)
        res.delete()
        return HttpResponse('''<script>alert('Deleted');window.location="/myapp/admin_view_course_management/"</script>''')
def delete_staff(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        res=Staff.objects.filter(id=id)
        res.delete()
        return HttpResponse('''<script>alert('Deleted');window.location="/myapp/admin_view_staff/"</script>''')
def delete_student(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        res=Student.objects.filter(id=id)
        res.delete()
        return HttpResponse('''<script>alert('Deleted');window.location="/myapp/admin_view_staff/"</script>''')
def delete_authority(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        res=Authority.objects.filter(id=id)
        res.delete()
        return HttpResponse('''<script>alert('Deleted');window.location="/myapp/admin_view_authority/"</script>''')

def edit_dept(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        res=Department.objects.get(id=id)
        return render(request,"admin/edit_dept.html",{'data':res})

def edit_dept_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        department_name = request.POST['textfield']
        id=request.POST['did']
        dobj = Department.objects.get(id=id)
        dobj.department_name = department_name
        dobj.save()
        return HttpResponse('''<script>alert('Successfully updated');window.location="/myapp/admin_view_department/"</script>''')

def edit_course(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        res=Course.objects.get(id=id)
        cobj=Department.objects.all()
        return render(request,"admin/edit_course_management.html",{'data':res,"data2":cobj})

def edit_course_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        department_name = request.POST['select']
        course_name = request.POST['textfield2']
        total_semester = request.POST['textfield']
        id=request.POST['id']
        cobj = Course.objects.get(id=id)
        cobj.course_name = course_name
        cobj.total_semester = total_semester
        d = Department.objects.get(id=department_name)
        cobj.DEPARTMENT = d
        cobj.save()
        return HttpResponse('''<script>alert('Successfully updated');window.location="/myapp/admin_view_course_management/"</script>''')

def edit_authority(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        request.session['a_id']=id
        res=Authority.objects.get(id=id)
        return render(request,"admin/edit_authority_management.html",{'data':res})

def edit_authority_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        id=request.session['a_id']

        name=request.POST['textfield']
        house_name=request.POST['textarea']
        place=request.POST['textfield2']
        city=request.POST['textfield3']
        state=request.POST['select']
        # import random
        # password=random.randint(0000,9999)
        # id=request.POST['aid']
        if 'fileField' in request.FILES:
            upload_a_photo=request.FILES['fileField']
            fs = FileSystemStorage()
            from datetime import datetime
            date= datetime.now().strftime("%Y%m%d-%H%M%S") + ".jpg"
            fn=fs.save(date,upload_a_photo)
            obj=Authority.objects.get(id=id)
            obj.upload_a_photo=fs.url(date)
            obj.save()
            return HttpResponse('''<script>alert('Successfully edited');window.location="/myapp/admin_view_authority/"</script>''')
        else:
            obj=Authority.objects.get(id=id)
            obj.authority_name=name
            obj.house_name=house_name
            obj.place=place
            obj.city=city
            obj.state=state
            obj.save()
            return HttpResponse('''<script>alert('Successfully edited');window.location="/myapp/admin_view_authority/"</script>''')


def edit_staff(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        res=Staff.objects.get(id=id)
        sobj=Department.objects.all()
        return render(request,"admin/edit_staff.html",{'data':res,"data2":sobj,'id':id})
def edit_staff_post(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        try:
            upload_a_photo = request.FILES['fileField']
            s = datetime.now().strftime("%Y%m%d-%H%M%S") + ".jpg"
            fs = FileSystemStorage()
            fn = fs.save(s, upload_a_photo)
            path = fs.url(s)

            department_name = request.POST['department']
            staff_name = request.POST['textfield2']
            gender = request.POST['RadioGroup1']

            email = request.POST['textfield4']
            phone_number = request.POST['textfield5']
            house_name_or_number = request.POST['textarea']
            place = request.POST['textfield6']
            city = request.POST['textfield7']
            state = request.POST['select']
            Staff.objects.filter(id=id).update(staff_name=staff_name, gender=gender,
                                               DEPARTMENT=department_name, upload_a_photo=path, email=email,
                                               phone=phone_number,
                                               houseno_name=house_name_or_number, place=place, city=city, state=state)
            return HttpResponse('''<script>alert('Successfully Added');window.location="/myapp/admin_view_staff/"</script>''')
        except Exception as e:
            department_name = request.POST['department']
            staff_name = request.POST['textfield2']
            gender = request.POST['RadioGroup1']

            email = request.POST['textfield4']
            phone_number = request.POST['textfield5']
            house_name_or_number = request.POST['textarea']
            place = request.POST['textfield6']
            city = request.POST['textfield7']
            state = request.POST['select']
            Staff.objects.filter(id=id).update(staff_name=staff_name, gender=gender,
                                               DEPARTMENT=department_name, email=email,
                                               phone=phone_number,
                                               houseno_name=house_name_or_number, place=place, city=city, state=state)
            return HttpResponse('''<script>alert('Successfully Added');window.location="/myapp/admin_view_staff/"</script>''')
def approve_student(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        var=Outpass.objects.filter(pk=id).update(check_status='approved')
        return HttpResponse('''<script>alert('Successfully approved');window.location="/myapp/admin_view_outpass_request/"</script>''')

def reject_student(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        var = Outpass.objects.filter(pk=id).update(check_status='rejected')
        return HttpResponse('''<script>alert('Successfully rejected');window.location="/myapp/admin_view_outpass_request/"</script>''')

def view_violence_details(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        vstobj = Violencesub.objects.filter(VIOLENCE_id=id)
        return render(request, 'admin/view_violence_more_student.html', {'data': vstobj})




# authority


def authority_home(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        return render(request,'authority/authorityindex.html')


def new_authority(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        return render(request,'authority/authorityindex.html')

def authority_view_profile(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        var=Authority.objects.get(LOGIN=request.session['lid'])
        return render(request,'authority/view_profile.html',{'data':var})

def authority_change_password_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        current_password=request.POST['textfield']
        new_password=request.POST['textfield2']
        confirm_password=request.POST['textfield3']
        cp = Login.objects.filter(password=current_password, id=request.session['lid'])
    if cp.exists():
        if new_password == confirm_password:
            cp1 = Login.objects.filter(password=current_password, id=request.session['lid']).update(
                password=confirm_password)
            return HttpResponse('''<script>alert('Successfully changed');window.location="/myapp/login/"</script>''')
        else:
            return HttpResponse('''<script>alert('Incorrect password');window.location="/myapp/authority_change_password/"</script>''')
    else:
        return HttpResponse('''<script>alert('Incorrect password');window.location="/myapp/authority_change_password/"</script>''')


def authority_change_password(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        return render(request,'authority/authority_change_password.html')

def view_outpass_request(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        vor=Outpass.objects.filter(check_status='pending')
        return render(request,'authority/view_outpass_request.html',{'data':vor})

def view_outpass_request_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        from1=request.POST['from']
        to=request.POST['to']
        vs=Outpass.objects.filter(date__range=[from1,to])
        return render(request, 'authority/view_outpass_request.html',{'data':vs})

def view_approved_outpass(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        vao=Outpass.objects.filter(check_status='approved')
        return render(request,"authority/view_aproved_outpass.html",{'data':vao})


def view_approved_outpass_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        from1 = request.POST['from']
        to = request.POST['to']
        vop = Outpass.objects.filter(date__range=[from1, to],check_status='approved')
        return render(request,"authority/view_aproved_outpass.html",{'data':vop})


def view_reject_outpass(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        vao=Outpass.objects.filter(check_status='rejected')

        return render(request,"authority/view_reject_outpass.html",{'data':vao})

def view_reject_outpass_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        from1 = request.POST['from']
        to = request.POST['to']
        vop = Outpass.objects.filter(date__range=[from1, to],check_status='rejected')
        return render(request,"authority/view_reject_outpass.html",{'data':vop})



def approve_outpass(request,id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        ao=Outpass.objects.filter(id=id).update(check_status='approved')
        return HttpResponse('''<script>alert('Approved');window.location="/myapp/view_approved_outpass/"</script>''')


def reject_outpass(request, id):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        ao = Outpass.objects.filter(id=id).update(check_status='rejected')
        return HttpResponse('''<script>alert('Rejected');window.location="/myapp/view_reject_outpass/"</script>''')

def checkinorout_report(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        var=Checkin_checkout.objects.all()
        return render(request,'authority/view_checkinorout_report.html',{'data':var})
def checkinorout_report_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        var=request.POST['textfield1']
        var2=request.POST['textfield2']
        var=Checkin_checkout.objects.filter(date__range=[var,var2])
        return render(request,'authority/view_checkinorout_report.html',{'data':var})

def view_violence_alert(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        var=Violencesub.objects.all()
        return render(request,'authority/view_violence_report_alert.html',{'data':var})

def view_violence_alert_post(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        var=request.POST['textfield1']
        var1=request.POST['textfield2']

        var3=Violencesub.objects.filtere(VIOLENCE__date__range=[var,var1])
        return render(request,'authority/view_violence_report_alert.html',{'data':var3})

def chat(request, toid):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert("pling ayeee");window.location='/myapp/login/'</script>''')
    else:
        # qry = Authority.objects.get(LOGIN_id= toid)
        return render(request, 'authority/Chat.html')
        # return render(request, 'authority/Chat.html', {'photo': qry.image, 'name': qry.name, 'toid': toid})
def logout(request):
    request.session['lid']=''
    return HttpResponse('''<script>alert('logout');window.location="/myapp/login/"</script>''')









def forget_password(request):
    return render(request,'forgotpassword.html')

def forget_password_post(request):
    em = request.POST['em_add']
    import random
    password = random.randint(00000000, 99999999)
    log = Login.objects.filter(username=em)
    if log.exists():
        logg = Login.objects.get(username=em)
        message = 'temporary password is ' + str(password)
        send_mail(
            'temp password',
            message,
            settings.EMAIL_HOST_USER,
            [em, ],
            fail_silently=False
        )
        logg.password = password
        logg.save()
        return HttpResponse('<script>alert("success");window.location="/myapp/login/"</script>')
    else:
        return HttpResponse('<script>alert("invalid email");window.location="/myapp/login/"</script>')






#security guard
# def new_security(request):
#     return render(request,'Security_Guard/new_security.html')
#
# def security_view_profile(request):
#     svp=Staff.objects.get(LOGIN=request.session['lid'])
#     return render(request, 'security_view_profile/', {'data': svp})



def flutter_login(request):
    username=request.POST['username']
    password=request.POST['password']
    lobj=Login.objects.filter(username=username,password=password)
    if lobj.exists():
        log=Login.objects.get(username=username,password=password)
        if log.type == 'parent':
            lid=log.id
            return JsonResponse({'status':'ok','lid':str(lid),'type':'parent'})
        elif log.type == 'security':
            lid=log.id
            return JsonResponse({'status':'ok','lid':str(lid),'type':'security'})
        else:
            return JsonResponse({'status':'no'})
    else:
        return JsonResponse({'status':'no'})


def parent_view_student(request):
    lid=request.POST['lid']
    var=Student.objects.filter(guardian_email=Login.objects.get(id=lid).username)
    l=[]
    for i in var:
        l.append({'id':i.id,'name':i.student_name,'gender':i.gender,
                  'dob': i.date_of_birth, 'photo': i.upload_a_photo,
                  'corse': i.COURSE.course_name,  'guardian': i.guardian_name,
                  'phone': i.guardian_phone_number,
                  'email': i.guardian_email, 'hname': i.house_name,
                  'place': i.place, 'city': i.city,
                  'state': i.state, 'sem': i.semester})
    return JsonResponse({'status':'ok','data':l})

def chat_with_authority(request):
    lid = request.POST['lid']


def parent_outpass_request(request):
    # lid=request.POST['lid']
    sid=request.POST['sid']
    date=request.POST['date']
    fromtime=request.POST['fromtime']
    totime=request.POST['totime']

    cobj=Outpass()
    cobj.date=date
    cobj.from_time=fromtime
    cobj.to_time=totime
    cobj.app_status='pending'
    cobj.check_status='requested'
    cobj.STUDENT_id=sid
    cobj.save()
    return JsonResponse({'status':'ok'})


def parent_view_outpass_status(request):
    lid=request.POST['lid']
    ses=Outpass.objects.filter(STUDENT__LOGIN_id=lid)
    l=[]
    for i in ses:
        l.append({'id':i.id,'date':i.date,'from_time':i.from_time,'to_time':i.to_time,
                  'app_status':i.app_status,'check_status':i.check_status})
    return JsonResponse({'status':'ok','data':l})


def parent_view_check_in_or_out(request):
    lid=request.POST['lid']
    ses=Checkin_checkout.objects.filter(STUDENT__LOGIN_id=lid)
    l=[]
    for i in ses:
        l.append({'id':i.id,'date':i.date,'time':i.time,'type':i.type})
    return JsonResponse({'status':'ok','data':l})

def parent_view_violence_report(request):
    var=Violencesub.objects.all()
    l=[]
    for i in var:
        l.append({'id':i.id,'violence':i.VIOLENCE.date,'photo':i.VIOLENCE.photo,'name':i.STUDENT.student_name})
    return JsonResponse({'status':'ok','data':l})

def parent_complaint_send(request):
    lid=request.POST['lid']

    from datetime import datetime
    date=datetime.now().date().today()
    status='pending'
    replay='pending'
    complaint=request.POST['complaint']
    obj=Complaint()
    obj.STUDENT=Student.objects.get(LOGIN_id=lid)
    obj.complaint=complaint
    obj.date=date
    obj.replay=replay
    obj.status=status
    obj.save()
    return JsonResponse({'status':'ok'})

def parent_view_replay(request):
    lid=request.POST['lid']
    var=Complaint.objects.filter(STUDENT__LOGIN_id=lid)
    l=[]
    for i in var:
        l.append({'id':i.id,'complaint':i.complaint,'date':i.date,'replay':i.replay,'status':i.status})
    return JsonResponse({'status':'ok','data':l})

def parent_change_password(request):
    lid=request.POST['lid']
    current_password=request.POST['current_passsword']
    new_password=request.POST['new_password']
    confirm_password=request.POST['confirm_password']
    if Login.objects.filter(id=lid,password=current_password).exists():
        obj=Login.objects.get(id=lid,password=current_password)
        obj.password=new_password
        obj.save()
        return JsonResponse({'status': 'ok'})
    else:
        return JsonResponse({'status': 'no'})


def parent_view_authority(request):
    ses=Authority.objects.filter(type='authority')
    l=[]
    for i in ses:
        l.append({'id':i.id,'LOGIN_id':i.LOGIN_id,'name':i.authority_name,
                  'photo':i.upload_a_photo,'hname':i.house_name,
                  'place':i.place,'city':i.city,
                  'state':i.state,'type':i.type,
                  'number':i.phone_number,'email':i.email})

    return JsonResponse({'status':'ok','data':l})


# --------------------------------security_guard--------------------------------------



def security_view_profile(request):
    lid=request.POST['lid']
    var=Staff.objects.get(LOGIN_id=lid)
    return JsonResponse({'status':'ok',"name":var.staff_name,"gender":var.gender,'date_of_birth':var.date_of_birth,'upload_a_photo':var.upload_a_photo,
                         'email':var.email,'phone':var.phone,'houseno_name':var.houseno_name,'place':var.place,
                         'city':var.city,'state':var.state})

def security_view_gatepass_request_and_allow(request):
    ses = Outpass.objects.all()
    l = []
    for i in ses:
        l.append({'id': i.id, 'date': i.date, 'from_time': i.from_time, 'to_time': i.to_time,
                  'app_status': i.app_status, 'check_status': i.check_status})
    return JsonResponse({'status': 'ok', 'data': l})


def security_violence_notification(request):
    v=Violence.objects.all()
    l = []
    for i in v:
        l.append({'id': i.id, 'date': i.date, 'photo': i.photo, 'time': i.time,
                  })
    return JsonResponse({'status':'ok',
                         'data': l})

def security_change_password(request):
    lid = request.POST['lid']
    current_password = request.POST['current_passsword']
    new_password = request.POST['new_password']
    if Login.objects.filter(id=lid, password=current_password).exists():
        obj = Login.objects.get(id=lid)
        obj.password = new_password
        obj.save()
        return JsonResponse({'status': 'ok'})
    else:
        return JsonResponse({'status': 'no'})

def Security_view_outpass_status(request):
    # lid=request.POST['lid']
    ses=Outpass.objects.all()
    l=[]
    for i in ses:
        l.append({'id':i.id,'date':i.date,'from_time':i.from_time,'to_time':i.to_time,
                  'app_status':i.app_status,
                  'check_status':i.check_status,
                  'name':i.STUDENT.student_name,
                  'photo':i.STUDENT.upload_a_photo,
                  'dept':i.STUDENT.COURSE.DEPARTMENT.department_name})
    return JsonResponse({'status':'ok','data':l})








##################chat


def chat1(request, id):
    request.session["userid"] = id
    cid = str(request.session["userid"])
    print(cid,"heloooo")
    request.session["new"] = cid
    # qry = Student.objects.get(LOGIN=cid)
    return render(request, "authority/Chat.html", {'photo': "/static/home/web/image/bg2.jpg", 'name': "parent", 'toid': str(request.session["userid"])})

def chat_view(request):
    fromid = request.session["lid"]
    toid = request.session["userid"]
    # qry = Student.objects.get(LOGIN=request.session["userid"])
    from django.db.models import Q
    res = Chat.objects.filter(Q(FROM_ID_id=fromid, TO_ID_id=toid) | Q(FROM_ID_id=toid, TO_ID_id=fromid)).order_by('id')
    l = []
    for i in res:
        l.append({"id": i.id, "message": i.message, "to": i.TO_ID_id, "date": i.date, "from": i.FROM_ID_id})
    return JsonResponse({'photo':'/static/home/web/images/bg2.jpg', "data": l, 'name': "parent", 'toid': request.session["userid"]})

def chat_send(request, msg):
    lid = request.session["lid"]
    toid = request.session["userid"]
    message = msg

    import datetime
    d = datetime.datetime.now().date()
    chatobt = Chat()
    chatobt.message = message
    chatobt.TO_ID_id = toid
    chatobt.FROM_ID_id = lid
    chatobt.date = d
    chatobt.save()

    return JsonResponse({"status": "ok"})

# flutter

def user_sendchat(request):
    FROM_id=request.POST['from_id']
    TOID_id=request.POST['to_id']
    msg=request.POST['message']

    from  datetime import datetime
    c=Chat()
    c.FROM_ID_id=FROM_id
    c.TO_ID_id=TOID_id
    c.message=msg
    c.date=datetime.now()
    c.save()
    return JsonResponse({'status':"ok"})


def user_viewchat(request):
    fromid = request.POST["from_id"]
    toid = request.POST["to_id"]
    from django.db.models import Q

    res = Chat.objects.filter(Q(FROM_ID_id=fromid, TO_ID_id=toid) | Q(FROM_ID_id=toid, TO_ID_id=fromid))
    l = []

    for i in res:
        l.append({"id": i.id, "msg": i.message, "from": i.FROM_ID_id, "date": i.date, "to": i.TO_ID_id})

    return JsonResponse({"status":"ok",'data':l})



def auth_view_parent(request):
    if request.session['lid'] == '':
        return HttpResponse('''<script>alert('You Are Logout!!!');window.location='/myapp/login/'</script>''')
    res=Student.objects.all()
    return render(request,"authority/view_student_parent.html",{'data':res})



def unotification(request):

    lid= request.POST["lid"]

    res= Violencesub.objects.filter(VIOLENCE__date=datetime.now())

    if res.exists():
        print("ok")
        return  JsonResponse({'status':'ok'})
    else:
        return  JsonResponse({'status':'no'})























