from django.urls import path
from .views import Show_All_Auther_List,Create_Auther,Del_Auther_of_List,Update_Auther_of_List,Detail_Auther_of_List,Show_List_or_Create_Auther,Detail_or_Update_or_Del_Auther_of_List
from .views import Show_All_Translater_List,Create_Translater,Del_Translater_of_List,Update_Translater_of_List,Detail_Translater_of_List,Show_List_or_Create_Translater,Detail_or_Update_or_Del_Translater_of_List
from .views import Show_All_Publisher_List,Create_Publisher,Del_Publisher_of_List,Update_Publisher_of_List,Detail_Publisher_of_List,Show_List_or_Create_Publisher,Detail_or_Update_or_Del_Publisher_of_List
from .views import Show_All_Category_List,Create_Category,Del_Category_of_List,Update_Category_of_List,Detail_Category_of_List,Show_List_or_Create_Category,Detail_or_Update_or_Del_Category_of_List
from .views import Show_All_Book_List,Create_Book,Del_Book_of_List,Update_Book_of_List,Detail_Book_of_List,Show_List_or_Create_Book,Detail_or_Update_or_Del_Book_of_List
from .views import Show_All_Narrator_List,Create_Narrator,Del_Narrator_of_List,Update_Narrator_of_List,Detail_Narrator_of_List,Show_List_or_Create_Narrator,Detail_or_Update_or_Del_Narrator_of_List

from .views import book_list_html

urlpatterns = [
    path('show-auther-list',Show_All_Auther_List.as_view()),
    path('create-auther',Create_Auther.as_view()),
    path('delete-auther/<str:pk>',Del_Auther_of_List.as_view()),
    path('update-auther/<str:pk>',Update_Auther_of_List.as_view()),
    path('detail-auther/<str:pk>',Detail_Auther_of_List.as_view()),
    path('show-list-or-create-auther',Show_List_or_Create_Auther.as_view()), 
    path('detail-or-update-or-delete-auther/<str:pk>',Detail_or_Update_or_Del_Auther_of_List.as_view()),

    path('show-translater-list',Show_All_Translater_List.as_view()),
    path('create-translater',Create_Translater.as_view()),
    path('delete-translater/<str:pk>',Del_Translater_of_List.as_view()),
    path('update-translater/<str:pk>',Update_Translater_of_List.as_view()),
    path('detail-translater/<str:pk>',Detail_Translater_of_List.as_view()),
    path('show-list-or-create-translater',Show_List_or_Create_Translater.as_view()), 
    path('detail-or-update-or-delete-translater/<str:pk>',Detail_or_Update_or_Del_Translater_of_List.as_view()),

    path('show-publisher-list',Show_All_Publisher_List.as_view()),
    path('create-publisher',Create_Publisher.as_view()),
    path('delete-publisher/<str:pk>',Del_Publisher_of_List.as_view()),
    path('update-publisher/<str:pk>',Update_Publisher_of_List.as_view()),
    path('detail-publisher/<str:pk>',Detail_Publisher_of_List.as_view()),
    path('show-list-or-create-publisher',Show_List_or_Create_Publisher.as_view()), 
    path('detail-or-update-or-delete-publisher/<str:pk>',Detail_or_Update_or_Del_Publisher_of_List.as_view()),

    path('show-category-list',Show_All_Category_List.as_view()),
    path('create-category',Create_Category.as_view()),
    path('delete-category/<str:pk>',Del_Category_of_List.as_view()),
    path('update-category/<str:pk>',Update_Category_of_List.as_view()),
    path('detail-category/<str:pk>',Detail_Category_of_List.as_view()),
    path('show-list-or-create-category',Show_List_or_Create_Category.as_view()), 
    path('detail-or-update-or-delete-category/<str:pk>',Detail_or_Update_or_Del_Category_of_List.as_view()),

    path('show-book-list',Show_All_Book_List.as_view()),
    path('create-book',Create_Book.as_view()),
    path('delete-book/<str:pk>',Del_Book_of_List.as_view()),
    path('update-book/<str:pk>',Update_Book_of_List.as_view()),
    path('detail-book/<str:pk>',Detail_Book_of_List.as_view()),
    path('show-list-or-create-book',Show_List_or_Create_Book.as_view()), 
    path('detail-or-update-or-delete-book/<str:pk>',Detail_or_Update_or_Del_Book_of_List.as_view()),

    path('show-narrator-list',Show_All_Narrator_List.as_view()),
    path('create-narrator',Create_Narrator.as_view()),
    path('delete-narrator/<str:pk>',Del_Narrator_of_List.as_view()),
    path('update-narrator/<str:pk>',Update_Narrator_of_List.as_view()),
    path('detail-narrator/<str:pk>',Detail_Narrator_of_List.as_view()),
    path('show-list-or-create-narrator',Show_List_or_Create_Narrator.as_view()), 
    path('detail-or-update-or-delete-narrator/<str:pk>',Detail_or_Update_or_Del_Narrator_of_List.as_view()),

     path('html-list/', book_list_html, name='book-list-html'),
]