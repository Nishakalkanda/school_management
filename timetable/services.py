from django.db import transaction
from django.shortcuts import get_object_or_404

from .models import TimeSlot, Timetable


class TimeSlotService:

    @staticmethod
    def get_time_slots():

        return TimeSlot.objects.all()

    @staticmethod
    def get_time_slot(pk):

        return get_object_or_404(
            TimeSlot,
            pk=pk,
        )

    @staticmethod
    @transaction.atomic
    def create_time_slot(data):

        return TimeSlot.objects.create(
            **data,
        )

    @staticmethod
    @transaction.atomic
    def update_time_slot(slot, data):

        for key, value in data.items():

            setattr(slot, key, value)

        slot.save()

        return slot

    @staticmethod
    @transaction.atomic
    def delete_time_slot(slot):

        slot.delete()
        
        
        
class TimetableService:

    @staticmethod
    def get_timetable():

        return (
            Timetable.objects.filter(
                is_active=True,
            )
            .select_related(
                "teacher__user",
                "school_class",
                "section",
                "subject",
                "time_slot",
            )
        )

    @staticmethod
    def get_timetable_by_id(pk):

        return get_object_or_404(
            Timetable,
            pk=pk,
            is_active=True,
        )

    @staticmethod
    @transaction.atomic
    def create_timetable(data):

        return Timetable.objects.create(
            **data,
        )

    @staticmethod
    @transaction.atomic
    def update_timetable(obj, data):

        for key, value in data.items():

            setattr(obj, key, value)

        obj.save()

        return obj

    @staticmethod
    @transaction.atomic
    def delete_timetable(obj):

        obj.is_active = False

        obj.save()     
        
        
     
    @staticmethod
    def get_timetable(filters=None):

            timetable = Timetable.objects.filter(
                is_active=True,
            ).select_related(
                "teacher__user",
                "school_class",
                "section",
                "subject",
                "time_slot",
            )

            if filters:

                if filters.get("school_class"):
                    timetable = timetable.filter(
                        school_class=filters["school_class"],
                    )

                if filters.get("section"):
                    timetable = timetable.filter(
                        section=filters["section"],
                    )

                if filters.get("day"):
                    timetable = timetable.filter(
                        day=filters["day"],
                    )

            return timetable.order_by(
                "day",
                "time_slot__start_time",
            )      
            
            
    @staticmethod
    def get_weekly_timetable(school_class=None, section=None):

        timetable = Timetable.objects.filter(
            is_active=True,
        ).select_related(
            "teacher__user",
            "subject",
            "time_slot",
            "school_class",
            "section",
        )

        if school_class:
            timetable = timetable.filter(
                school_class=school_class,
            )

        if section:
            timetable = timetable.filter(
                section=section,
            )

        time_slots = TimeSlot.objects.all()

        days = [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
        ]

        table = []

        for slot in time_slots:

            lectures = []

            for day in days:

                lecture = timetable.filter(
                    day=day,
                    time_slot=slot,
                ).first()

                lectures.append(lecture)

            table.append(
                {
                    "slot": slot,
                    "lectures": lectures,
                }
            )

        return table, days
    
    
    @staticmethod
    def get_teacher_timetable(teacher):

        return (
            Timetable.objects.filter(
                teacher=teacher,
                is_active=True,
            )
            .select_related(
                "school_class",
                "section",
                "subject",
                "time_slot",
            )
            .order_by(
                "day",
                "time_slot__start_time",
            )
        )    
        
        
    @staticmethod
    def get_student_timetable(student):

            return (
                Timetable.objects.filter(
                    school_class=student.school_class,
                    section=student.section,
                    is_active=True,
                )
                .select_related(
                    "teacher__user",
                    "subject",
                    "time_slot",
                )
                .order_by(
                    "day",
                    "time_slot__start_time",
                )
            )