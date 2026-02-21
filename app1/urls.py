from django.urls import path
from . import views

urlpatterns = [
   
    path('',views.home, name='home'),
    path('index/',views.index,name='index'),
    path('data/',views.data,name='data'),
    path('persons/',views.list_persons,name='view_persons'),
    path('delete_person/<int:person_id> ',views.delete_person,name='delete_person'),
    path('prsn/',views.create_person,name='create_person'),
    path('edit_person/<int:id>',views.update_person,name='update_person')
]