from django.shortcuts import render

def teacher_list(request, msg):
    teachers = ["Mr. Kumar", "Ms. Priya"]

    return render(request, 'teachers.html', {
        'teachers': teachers,
        'message': msg
    })