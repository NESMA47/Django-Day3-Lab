from rest_framework import serializers
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from .models import Student, Course, Teacher, Enrollment

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'

class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['age', 'gender', 'level']

class TeacherViewSet(ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['age', 'gender']

class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['name', 'level']

    @action(detail=True, methods=['post'])
    def assign_teacher(self, request, pk=None):
        course = self.get_object()
        teacher_id = request.data.get('teacher_id')
        if teacher_id:
            try:
                course.teacher = Teacher.objects.get(id=teacher_id)
                course.save()
                return Response({'status': 'Teacher assigned successfully'})
            except Teacher.DoesNotExist:
                return Response({'error': 'Teacher not found'}, status=status.HTTP_404_NOT_FOUND)
        course.teacher = None
        course.save()
        return Response({'status': 'Teacher unassigned successfully'})

class EnrollmentViewSet(ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer

    def create(self, request, *args, **kwargs):
        student_id = request.data.get('student')
        course_id = request.data.get('course')
        grade = request.data.get('grade')

        try:
            student = Student.objects.get(id=student_id)
            course = Course.objects.get(id=course_id)
        except (Student.DoesNotExist, Course.DoesNotExist):
            return Response({'error': 'Student or Course not found'}, status=status.HTTP_404_NOT_FOUND)

        if student.level != course.level:
            return Response({'error': 'Student level does not match Course level'}, status=status.HTTP_400_BAD_REQUEST)

        if not course.teacher:
            return Response({'error': 'Cannot enroll in a course with no teacher'}, status=status.HTTP_400_BAD_REQUEST)

        enrollment = Enrollment.objects.create(student=student, course=course, grade=grade)
        return Response({'status': 'Enrolled successfully', 'id': enrollment.id}, status=status.HTTP_201_CREATED)