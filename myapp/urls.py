
from django.urls import path,include

from myapp import views

urlpatterns = [

    path('login/',views.login),
    path('login_post/',views.login_post),
    path('admin_change_password/',views.admin_change_password),
    path('admin_change_password_post/',views.admin_change_password_post),
    path('admin_add_dept/',views.admin_add_dept),
    path('admin_add_dept_post/',views.admin_add_dept_post),
    path('admin_view_department/',views.admin_view_department),
    path('admin_view_department_post/',views.admin_view_department_post),
    path('admin_course_management/',views.admin_course_management),
    path('admin_course_management_post/',views.admin_course_management_post),
    path('admin_view_course_management/',views.admin_view_course_management),
    path('admin_view_course_management_post/',views.admin_view_course_management_post),
    path('admin_staff_management/',views.admin_staff_management),
    path('admin_staff_management_post/',views.admin_staff_management_post),
    path('admin_view_staff/',views.admin_view_staff),
    path('admin_view_staff_post/',views.admin_view_staff_post),
    path('admin_student_management/',views.admin_student_management),
    path('admin_student_management_post/',views.admin_student_management_post),

    path('admineditstudent_POST/',views.admineditstudent_POST),

    path('admineditstudent/<id>',views.admineditstudent),
    path('admindeletestudent/<id>',views.admindeletestudent),

    path('admin_view_student/',views.admin_view_student),
    path('admin_view_student_post/',views.admin_view_student_post),
    path('admin_authority_management/',views.admin_authority_management),
    path('admin_authority_management_post/',views.admin_authority_management_post),
    path('admin_view_authority/',views.admin_view_authority),
    path('admin_view_authority_post/',views.admin_view_authority_post),
    path('admin_view_checkinorout/',views.admin_view_checkinorout),
    path('admin_view_checkinorout_post/',views.admin_view_checkinorout_post),
    path('admin_view_late_come_report/',views.admin_view_late_come_report),
    path('admin_view_late_come_report_post/',views.admin_view_late_come_report_post),
    path('admin_view_outpass_request/',views.admin_view_outpass_request),
    path('admin_view_outpass_request_post/',views.admin_view_outpass_request_post),
    path('admin_view_violence_report/',views.admin_view_violence_report),
    path('admin_view_violence_report_post/',views.admin_view_violence_report_post),
    path('adminhome/',views.adminhome),
    path('delete_dept/<id>',views.delete_dept),
    path('delete_course/<id>',views.delete_course),
    path('delete_staff/<id>',views.delete_staff),
    path('delete_authority/<id>',views.delete_authority),
    path('edit_course/<id>',views.edit_course),
    path('edit_course_post/',views.edit_course_post),
    path('edit_dept/<id>',views.edit_dept),
    path('edit_dept_post/',views.edit_dept_post),
    path('edit_staff/<id>',views.edit_staff),
    path('edit_staff_post/<id>',views.edit_staff_post),
    path('edit_authority/<id>',views.edit_authority),
    path('edit_authority_post/',views.edit_authority_post),
    path('approve_student/<id>',views.approve_student),
    path('reject_student/<id>',views.reject_student),
    path('view_violence_details/<id>',views.view_violence_details),
    path('new_authority/',views.new_authority),
    path('authority_view_profile/',views.authority_view_profile),
    path('authority_change_password_post/',views.authority_change_password_post),
    path('authority_change_password/',views.authority_change_password),
    path('view_outpass_request/',views.view_outpass_request),
    path('view_outpass_request_post/',views.view_outpass_request_post),
    path('view_approved_outpass/',views.view_approved_outpass),
    path('view_reject_outpass/',views.view_reject_outpass),
    path('view_reject_outpass_post/',views.view_reject_outpass_post),
    path('view_approved_outpass_post/',views.view_approved_outpass_post),
    path('approve_outpass/<id>',views.approve_outpass),
    path('reject_outpass/<id>',views.reject_outpass),
    path('checkinorout_report/',views.checkinorout_report),
    path('checkinorout_report_post/',views.checkinorout_report_post),
    path('view_violence_alert/',views.view_violence_alert),
    path('view_violence_alert_post/',views.view_violence_alert_post),
    path('chat/<toid>',views.chat),
    path('authority_home/',views.authority_home),
    path('logout/',views.logout),

    #############################
    path('flutter_login/',views.flutter_login),
    path('parent_view_student/',views.parent_view_student),
    path('parent_outpass_request/', views.parent_outpass_request),
    path('parent_view_outpass_status/', views.parent_view_outpass_status),
    path('parent_view_check_in_or_out/', views.parent_view_check_in_or_out),
    path('parent_view_violence_report/', views.parent_view_violence_report),
    path('parent_complaint_send/', views.parent_complaint_send),
    path('parent_change_password/', views.parent_change_password),
    path('parent_view_authority/', views.parent_view_authority),
    path('parent_view_replay/', views.parent_view_replay),

   ###########################################

    path('security_view_profile/',views.security_view_profile),
    path('security_view_gatepass_request_and_allow/', views.security_view_gatepass_request_and_allow),
    # path('Security_view_outpass_status/', views.Security_view_outpass_status),
    path('and_guard_view_outpass_status/', views.Security_view_outpass_status),
    path('security_violence_notification/', views.security_violence_notification),
    path('security_change_password/', views.security_change_password),
    # path('security_violence_notification/', views.security_violence_notification),



    path('chat1/<id>', views.chat1),
    path('chat_view/', views.chat_view),
    path('chat_send/<msg>', views.chat_send),

    path('user_sendchat/', views.user_sendchat),
    path('user_viewchat/', views.user_viewchat),

    path('auth_view_parent/', views.auth_view_parent),
    path('forget_password/', views.forget_password),
    path('forget_password_post/', views.forget_password_post),

    path('unotification/',views.unotification),


]
