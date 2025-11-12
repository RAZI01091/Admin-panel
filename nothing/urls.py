from django.urls import path,include
from nothing import views


urlpatterns = [
    path('signup/',views.signup,name='signup'),
    path('',views.login,name='login'),
    path('admin',views.admin,name='admin'),
    path('adduser/',views.adduser,name='adduser'),
    path('delete/<int:id>',views.delete,name='delete'),
    path('block/<int:id>',views.block,name='block'),
    path('edit/<int:id>',views.edit,name='edit'),


]

