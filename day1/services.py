from .models import Student, Course, Teacher, Enrollment

def enroll_student_in_course(student_id, course_id, grade_val=None):
    try:
        student = Student.objects.get(id=student_id)
        course = Course.objects.get(id=course_id)
        
        enrollment = Enrollment(student=student, course=course, grade=grade_val if grade_val else None)
        enrollment.save()
        return {"success": True, "message": f"Student successfully enrolled in {course.name}."}
        
    except Exception as e:
        return {"success": False, "message": str(e).replace("[", "").replace("]", "").replace("'", "")}


def assign_teacher_to_course(course_id, teacher_id):
    try:
        course = Course.objects.get(id=course_id)
        teacher = Teacher.objects.get(id=teacher_id) if teacher_id else None
        
        course.teacher = teacher
        course.save()
        return {"success": True, "message": f"Teacher {teacher.name if teacher else 'None'} successfully assigned to the course."}
    except Exception as e:
        return {"success": False, "message": str(e)}


def get_filtered_students(**kwargs):
    return Student.objects.filter(**kwargs)

def get_all_courses():
    return Course.objects.all()

def get_all_teachers():
    return Teacher.objects.all()

def get_all_enrollments():
    return Enrollment.objects.all()