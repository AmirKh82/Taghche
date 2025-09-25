from django.urls import path
from .views import Show_All_User_List,Create_User,Del_User_of_List,Update_User_of_List,Detail_User_of_List,Show_List_or_Create_User,Detail_or_Update_or_Del_User_of_List
from .views import Show_All_Order_List,Create_Order,Del_Order_of_List,Update_Order_of_List,Detail_Order_of_List,Show_List_or_Create_Order,Detail_or_Update_or_Del_Order_of_List

urlpatterns = [
    path('show-user-list',Show_All_User_List.as_view()),
    path('create-user',Create_User.as_view()),
    path('delete-user/<str:pk>',Del_User_of_List.as_view()),
    path('update-user/<str:pk>',Update_User_of_List.as_view()),
    path('detail-user/<str:pk>',Detail_User_of_List.as_view()),
    path('show-list-or-create-user',Show_List_or_Create_User.as_view()), 
    path('detail-or-update-or-delete-user/<str:pk>',Detail_or_Update_or_Del_User_of_List.as_view()),

    path('show-order-list',Show_All_Order_List.as_view()),
    path('create-order',Create_Order.as_view()),
    path('delete-order/<str:pk>',Del_Order_of_List.as_view()),
    path('update-order/<str:pk>',Update_Order_of_List.as_view()),
    path('detail-order/<str:pk>',Detail_Order_of_List.as_view()),
    path('show-list-or-create-order',Show_List_or_Create_Order.as_view()), 
    path('detail-or-update-or-delete-order/<str:pk>',Detail_or_Update_or_Del_Order_of_List.as_view()),
]