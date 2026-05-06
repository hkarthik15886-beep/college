from django.shortcuts import render

def student_list(request, msg):
    students = ["John", "Alice", "Ravi"]

    return render(request, 'students.html', {
        'students': students,
        'message': msg
    })