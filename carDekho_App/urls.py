from django.urls import path
from .views import *

urlpatterns = [
    path('list',car_list_view , name='CarListData'),   # name m vhi name dena jo model k class ka nam ho 
    path('<int:pk>', car_detail_view , name='car_detail'),   # name m vhi name dena jo model k class ka nam ho 
    path('showroom', Showroom_View.as_view() , name='showroomListData'),   # .as_view isliye bhej rhe qki ye class based view h  
    path('showroom/<int:pk>', Showroom_detail_View.as_view() , name='showroomListData'),   # name m vhi name dena jo model k class ka nam ho 
]
