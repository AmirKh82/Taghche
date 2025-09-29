from django.shortcuts import render
from .serializers import Auther_Serializers,Translater_Serializers,Publisher_Serializers,Category_Serializers,Book_Serializers,Narrator_Serializers
from rest_framework.generics import ListAPIView,CreateAPIView,DestroyAPIView,UpdateAPIView,RetrieveAPIView,ListCreateAPIView,RetrieveUpdateDestroyAPIView
from .models import Auther,Translater,Publisher,Category,Book,Narrator
# Create your views here.

class Show_All_Auther_List(ListAPIView):
    queryset = Auther.objects.all()
    serializer_class = Auther_Serializers

class Create_Auther(CreateAPIView):
    queryset = Auther.objects.all()
    serializer_class = Auther_Serializers

class Del_Auther_of_List(DestroyAPIView):
    queryset = Auther.objects.all()
    serializer_class = Auther_Serializers

class Update_Auther_of_List(UpdateAPIView):
    queryset = Auther.objects.all()
    serializer_class = Auther_Serializers

class Detail_Auther_of_List(RetrieveAPIView):
    queryset = Auther.objects.all()
    serializer_class = Auther_Serializers
    
class Show_List_or_Create_Auther(ListCreateAPIView):
    queryset = Auther.objects.all()
    serializer_class = Auther_Serializers

class Detail_or_Update_or_Del_Auther_of_List(RetrieveUpdateDestroyAPIView):
    queryset = Auther.objects.all()
    serializer_class = Auther_Serializers



class Show_All_Translater_List(ListAPIView):
    queryset = Translater.objects.all()
    serializer_class = Translater_Serializers

class Create_Translater(CreateAPIView):
    queryset = Translater.objects.all()
    serializer_class = Translater_Serializers

class Del_Translater_of_List(DestroyAPIView):
    queryset = Translater.objects.all()
    serializer_class = Translater_Serializers

class Update_Translater_of_List(UpdateAPIView):
    queryset = Translater.objects.all()
    serializer_class = Translater_Serializers

class Detail_Translater_of_List(RetrieveAPIView):
    queryset = Translater.objects.all()
    serializer_class = Translater_Serializers
    
class Show_List_or_Create_Translater(ListCreateAPIView):
    queryset = Translater.objects.all()
    serializer_class = Translater_Serializers

class Detail_or_Update_or_Del_Translater_of_List(RetrieveUpdateDestroyAPIView):
    queryset = Translater.objects.all()
    serializer_class = Translater_Serializers



class Show_All_Publisher_List(ListAPIView):
    queryset = Publisher.objects.all()
    serializer_class = Publisher_Serializers

class Create_Publisher(CreateAPIView):
    queryset = Publisher.objects.all()
    serializer_class = Publisher_Serializers

class Del_Publisher_of_List(DestroyAPIView):
    queryset = Publisher.objects.all()
    serializer_class = Publisher_Serializers

class Update_Publisher_of_List(UpdateAPIView):
    queryset = Publisher.objects.all()
    serializer_class = Publisher_Serializers

class Detail_Publisher_of_List(RetrieveAPIView):
    queryset = Publisher.objects.all()
    serializer_class = Publisher_Serializers
    
class Show_List_or_Create_Publisher(ListCreateAPIView):
    queryset = Publisher.objects.all()
    serializer_class = Publisher_Serializers

class Detail_or_Update_or_Del_Publisher_of_List(RetrieveUpdateDestroyAPIView):
    queryset = Publisher.objects.all()
    serializer_class = Publisher_Serializers



class Show_All_Category_List(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = Category_Serializers

class Create_Category(CreateAPIView):
    queryset = Category.objects.all()
    serializer_class = Category_Serializers

class Del_Category_of_List(DestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = Category_Serializers

class Update_Category_of_List(UpdateAPIView):
    queryset = Category.objects.all()
    serializer_class = Category_Serializers

class Detail_Category_of_List(RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = Category_Serializers
    
class Show_List_or_Create_Category(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = Category_Serializers

class Detail_or_Update_or_Del_Category_of_List(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = Category_Serializers



class Show_All_Book_List(ListAPIView):
    queryset = Book.objects.all()
    serializer_class = Book_Serializers

class Create_Book(CreateAPIView):
    queryset = Book.objects.all()
    serializer_class = Book_Serializers

class Del_Book_of_List(DestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = Book_Serializers

class Update_Book_of_List(UpdateAPIView):
    queryset = Book.objects.all()
    serializer_class = Book_Serializers

class Detail_Book_of_List(RetrieveAPIView):
    queryset = Book.objects.all()
    serializer_class = Book_Serializers
    
class Show_List_or_Create_Book(ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = Book_Serializers

class Detail_or_Update_or_Del_Book_of_List(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = Book_Serializers



class Show_All_Narrator_List(ListAPIView):
    queryset = Narrator.objects.all()
    serializer_class = Narrator_Serializers

class Create_Narrator(CreateAPIView):
    queryset = Narrator.objects.all()
    serializer_class = Narrator_Serializers

class Del_Narrator_of_List(DestroyAPIView):
    queryset = Narrator.objects.all()
    serializer_class = Narrator_Serializers

class Update_Narrator_of_List(UpdateAPIView):
    queryset = Narrator.objects.all()
    serializer_class = Narrator_Serializers

class Detail_Narrator_of_List(RetrieveAPIView):
    queryset = Narrator.objects.all()
    serializer_class = Narrator_Serializers
    
class Show_List_or_Create_Narrator(ListCreateAPIView):
    queryset = Narrator.objects.all()
    serializer_class = Narrator_Serializers

class Detail_or_Update_or_Del_Narrator_of_List(RetrieveUpdateDestroyAPIView):
    queryset = Narrator.objects.all()
    serializer_class = Narrator_Serializers


# New view for displaying all books in HTML

# def book_list_view(request):
    # books = Book.objects.all()
    # return render(request, 'book_list.html', {'books': books})


def book_list_html(request):
    books = Book.objects.all()
    context = {
        'books': books
    }
    return render(request, 'book_list.html', context)  