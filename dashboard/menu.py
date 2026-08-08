ADMIN_MENU = [
    {"title": "Dashboard", "icon": "bi-speedometer2", "url": "dashboard:admin"},
    {"title": "Teachers", "icon": "bi-person-workspace", "url": "teachers:list"},
    {"title": "Students", "icon": "bi-people", "url": "students:list"},
    {"title": "Attendance", "icon": "bi-calendar-check", "url": "attendance:list"},
    {"title": "Homework", "icon": "bi-book", "url": "homework:list"},
    {"title": "Assignments", "icon": "bi-journal-text", "url": "assignments:list"},
    
    {
    "title": "Notices",
    "icon": "bi-megaphone",
    "url": "notices:list",
},
    
    {
    "title": "Timetable",
    "icon": "bi-calendar3",
    "children": [

        {
            "title": "Time Slots",
            "url": "timetable:time_slot_list",
        },

        {
            "title": "Class Timetable",
            "url": "timetable:list",
        },

    ],
},
    
]

TEACHER_MENU = [
    
    {
    "title": "Notices",
    "icon": "bi-megaphone",
    "url": "notices:list",
},

    {
        "title": "Dashboard",
        "url": "dashboard:teacher",
        "icon": "bi-speedometer2",
    },

    {
    "title": "Attendance",
    "icon": "bi-calendar-check",
    "children": [

        {
            "title": "Mark Attendance",
            "url": "attendance:mark",
        },

        {
            "title": "Attendance Records",
            "url": "attendance:list",
        },

        {
            "title": "Daily Report",
            "url": "attendance:daily_report",
        },

        {
            "title": "Monthly Report",
            "url": "attendance:monthly_report",
        },

    ],
},

    {
        "title": "Homework",
        "url": "homework:list",
        "icon": "bi-book",
    },

    {
        "title": "Assignments",
        "icon": "bi-journal-text",
        "children": [

            {
                "title": "Assignment List",
                "url": "assignments:list",
            },

            {"title": "Student Submissions","url": "assignments:teacher_submissions",},],},
    
    {
    "title": "Timetable",
    "icon": "bi-calendar3",
    "children": [

        {
            "title": "My Timetable",
            "url": "timetable:teacher_timetable",
        },

    ],
},

]



STUDENT_MENU = [
    {"title": "Dashboard", "icon": "bi-speedometer2", "url": "dashboard:student"},
    {"title": "My Attendance", "icon": "bi-calendar-check", "url": "attendance:student_list"},
    {"title": "Homework", "icon": "bi-book", "url": "homework:student_list"},
    {"title": "Assignments", "icon": "bi-journal-text", "url": "assignments:student_list"},
    
    {
    "title": "Notices",
    "icon": "bi-megaphone",
    "url": "notices:list",
},
    
   {
    "title": "Timetable",
    "icon": "bi-calendar3",
    "children": [
        {
            "title": "My Timetable",
            "url": "timetable:student_timetable",
        },
    ],
},
]