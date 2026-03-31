from django.shortcuts import render, redirect
from .models import StudentCourse

def student_list(request):

    if request.method == "POST":

        # 👉 CHECK BUTTON ACTIONS
        action = request.POST.get('action')

        # ✅ CLEAR SESSION
        if action == 'clear_session':
            request.session.flush()
            return redirect('student_list')

        # ✅ CLEAR COOKIES
        if action == 'clear_cookies':
            response = redirect('student_list')
            response.delete_cookie('last_student_cookie')
            response.delete_cookie('last_course')
            return response

        # 👉 GET FORM DATA (SAFE)
        student_name = request.POST.get('student_name')
        roll_number = request.POST.get('roll_number')
        course_name = request.POST.get('course_name')
        email = request.POST.get('email')
        image = request.POST.get('image')

        # ✅ VALIDATION
        if not student_name:
            return render(request, 'students/student_list.html', {
                'students': StudentCourse.objects.all(),
                'error': "Student name is required ❗"
            })

        # ✅ SAVE DATA
        StudentCourse.objects.create(
            student_name=student_name,
            roll_number=roll_number,
            course_name=course_name,
            email=email,
            image=image
        )

        # ✅ SESSION
        request.session['last_student'] = student_name
        request.session['visit_count'] = request.session.get('visit_count', 0) + 1

        # ✅ COOKIE
        response = redirect('student_list')
        response.set_cookie('last_student_cookie', student_name, max_age=60*60*24*7)
        response.set_cookie('last_course', course_name, max_age=60*60*24*7)

        return response

    # 👉 GET DATA
    students = StudentCourse.objects.all()

    context = {
        'students': students,

        # SESSION
        'last_student_session': request.session.get('last_student', 'Not set'),
        'visit_count': request.session.get('visit_count', 0),

        # COOKIES
        'last_student_cookie': request.COOKIES.get('last_student_cookie', 'Not set'),
        'last_course': request.COOKIES.get('last_course', 'Not set'),
    }

    return render(request, 'students/student_list.html', context)


# ✅ DELETE
def delete_student(request, id):
    student = StudentCourse.objects.get(id=id)
    student.delete()
    return redirect('student_list')


# ✅ UPDATE
def update_student(request, id):
    student = StudentCourse.objects.get(id=id)

    if request.method == "POST":
        student.student_name = request.POST.get('student_name')
        student.roll_number = request.POST.get('roll_number')
        student.course_name = request.POST.get('course_name')
        student.email = request.POST.get('email')
        student.image = request.POST.get('image')

        student.save()
        return redirect('student_list')

    return render(request, 'students/update.html', {'student': student})