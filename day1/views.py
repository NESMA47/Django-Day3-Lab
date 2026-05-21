from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Teacher, Course, Student, Enrollment
from . import services 

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def dashboard(request):
    # ==========================================
    # 1. جزء الـ POST: استقبال عمليات الإضافة والتعديل والحذف
    # ==========================================
    if request.method == "POST":
        action = request.POST.get("action")
        
        # أ) تسجيل طالب في كورس (العملية القديمة)
        if action == "add_course":
            result = services.enroll_student_in_course(
                student_id=request.POST.get("student"),
                course_id=request.POST.get("course"),
                grade_val=request.POST.get("grade")
            )
            if result["success"]:
                messages.success(request, result["message"])
            else:
                messages.error(request, result["message"])

        # ب) تعيين معلم لكورس (العملية القديمة)
        elif action == "assign_teacher":
            result = services.assign_teacher_to_course(
                course_id=request.POST.get("course"),
                teacher_id=request.POST.get("teacher")
            )
            if result["success"]:
                messages.success(request, result["message"])
            else:
                messages.error(request, result["message"])

        # ج) إضافة طالب جديد (مع رفع الصورة)
        elif action == "add_student":
            try:
                phone = request.POST.get("phone")
                age = request.POST.get("age")
                gender = request.POST.get("gender")
                address = request.POST.get("address")
                level = request.POST.get("level")
                image = request.FILES.get("image") # لقط الصورة هنا
                
                student = Student(phone=phone, age=age, gender=gender, address=address, level=level, image=image)
                student.save()
                messages.success(request, "Student added successfully!")
            except Exception as e:
                messages.error(request, f"Error adding student: {e}")

        # د) إضافة كورس جديد
        elif action == "add_course_core":
            try:
                name = request.POST.get("name")
                hours = request.POST.get("hours")
                level = request.POST.get("level")
                
                course = Course(name=name, hours=hours, level=level)
                course.save()
                messages.success(request, "Course added successfully!")
            except Exception as e:
                messages.error(request, f"Error adding course: {e}")

        # هـ) إضافة معلم جديد
        elif action == "add_teacher":
            try:
                name = request.POST.get("name")
                age = request.POST.get("age")
                salary = request.POST.get("salary")
                
                teacher = Teacher(name=name, age=age, salary=salary)
                teacher.save()
                messages.success(request, "Teacher added successfully!")
            except Exception as e:
                messages.error(request, f"Error adding teacher: {e}")

        # و) تعديل بيانات طالب حالي
        elif action == "edit_student":
            try:
                student_id = request.POST.get("student_id")
                student = Student.objects.get(id=student_id)
                
                student.phone = request.POST.get("phone")
                student.age = request.POST.get("age")
                student.gender = request.POST.get("gender")
                student.address = request.POST.get("address")
                student.level = request.POST.get("level")
                
                # لو الأدمن رفع صورة جديدة نحدثها، لو مرفعش تفضل القديمة زي ما هي
                if request.FILES.get("image"):
                    student.image = request.FILES.get("image")
                    
                student.save()
                messages.success(request, f"Student ID {student_id} updated successfully!")
            except Exception as e:
                messages.error(request, f"Error updating student: {e}")

        # ز) حذف طالب
        elif action == "delete_student":
            try:
                student_id = request.POST.get("student_id")
                student = Student.objects.get(id=student_id)
                student.delete()
                messages.success(request, f"Student ID {student_id} has been deleted.")
            except Exception as e:
                messages.error(request, f"Error deleting student: {e}")
                
        return redirect("dashboard")

    # ==========================================
    # 2. جزء الـ GET: قراءة البيانات وتشغيل فلاتر البحث
    # ==========================================
    level_filter = request.GET.get('level_filter', '')
    gender_filter = request.GET.get('gender_filter', '')

    # بناء ديكشنري الشروط ديناميكياً
    filter_kwargs = {}
    if level_filter:
        filter_kwargs['level'] = level_filter
    if gender_filter:
        filter_kwargs['gender'] = gender_filter

    # استدعاء دالة الفلترة الذكية بتاعتك من الـ services
    filtered_students = services.get_filtered_students(**filter_kwargs)

    context = {
        "students": filtered_students, 
        "courses": services.get_all_courses(),
        "teachers": services.get_all_teachers(),
        "enrollments": services.get_all_enrollments(),
        "level_filter": level_filter,   # بنرجعهم عشان الـ UI يثبت الاختيار
        "gender_filter": gender_filter,
    }
    return render(request, "dashboard.html", context)