from django.db import transaction
from django.shortcuts import get_object_or_404

from .models import Assignment, AssignmentSubmission


class AssignmentService:

    @staticmethod
    @transaction.atomic
    def create_assignment(teacher, data):
        return Assignment.objects.create(
            teacher=teacher,
            **data,
        )

    @staticmethod
    def get_assignment_list():
        return (
            Assignment.objects.filter(
                is_active=True,
            )
            .select_related(
                "teacher__user",
                "school_class",
                "section",
                "subject",
            )
        )

    @staticmethod
    def get_assignment(pk):
        return get_object_or_404(
            Assignment,
            pk=pk,
            is_active=True,
        )

    @staticmethod
    @transaction.atomic
    def update_assignment(assignment, data):

        for key, value in data.items():
            setattr(assignment, key, value)

        assignment.save()

        return assignment

    @staticmethod
    @transaction.atomic
    def delete_assignment(assignment):

        assignment.is_active = False
        assignment.save()

    @staticmethod
    def get_submission_by_id(pk):

        return AssignmentSubmission.objects.select_related(
            "student__user",
            "assignment",
        ).get(
            pk=pk,
            is_active=True,
        )
        
    @staticmethod
    def get_student_assignments(student):

        return (
            Assignment.objects.filter(
                school_class=student.school_class,
                section=student.section,
                is_active=True,
            )
            .select_related(
                "teacher__user",
                "subject",
            )
            .order_by("-assigned_date")
        )    
        
        
    @staticmethod
    @transaction.atomic
    def submit_assignment(
        assignment,
        student,
        solution,
    ):

        submission, created = (
            AssignmentSubmission.objects.update_or_create(
                assignment=assignment,
                student=student,
                defaults={
                    "solution": solution,
                },
            )
        )

        return submission    


    @staticmethod
    def get_submission(
        assignment,
        student,
    ):

        return AssignmentSubmission.objects.filter(
            assignment=assignment,
            student=student,
            is_active=True,
        ).first()
        
        
        
    @staticmethod
    def get_submission_list(
        assignment,
    ):

        return (
            AssignmentSubmission.objects.filter(
                assignment=assignment,
                is_active=True,
            )
            .select_related(
                "student__user",
            )
            .order_by(
                "student__roll_number",
            )
        )    
        
        
    @staticmethod
    @transaction.atomic
    def review_submission(
        submission,
        data,
    ):

        submission.marks_obtained = data["marks_obtained"]
        submission.remarks = data["remarks"]
        submission.status = data["status"]

        submission.save()

        return submission  
    
    
    
    @staticmethod
    def get_student_assignment(student, pk):

        return get_object_or_404(
            Assignment,
            pk=pk,
            school_class=student.school_class,
            section=student.section,
            is_active=True,
        )    
    
    
    
    