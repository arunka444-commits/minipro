from django.urls import path

from miniapp import views

urlpatterns = [
    path('', views.home_view, name='home_view'),
    path('about_view/', views.about_view, name='about_view'),
    path('login_view/', views.login_view, name='login_view'),
    path('signup_view/', views.signup_view, name='signup_view'),
    path('table_view/', views.table_view, name='table_view'),
    path('usercreate/', views.usercreate, name='usercreate'),
    path('admin_view/', views.admin_view, name='admin_view'),
    path('register_view/', views.register_view, name='register_view'),
    path('db/', views.db, name='db'),
    path('table/', views.table, name='table'),
    path('patient/<int:pk>/', views.patientdetail_view, name='patientdetail_view'),
    path('edit<int:pk>/', views.edit, name='edit'),
    path('delete<int:pk>/', views.delete, name='delete'),
    path('editdetail<int:pk>/', views.editdetail, name='editdetail'),
    path("userlist/", views.userlist, name="userlist"),
]
