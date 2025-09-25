from django.shortcuts import render
from rest_framework.generics import ListAPIView,CreateAPIView,DestroyAPIView,UpdateAPIView,RetrieveAPIView,ListCreateAPIView,RetrieveUpdateDestroyAPIView
from .models import Order,User
from .serializers import Order_Serializers,User_Serializers
# Create your views here.

class Show_All_User_List(ListAPIView):
    queryset = User.objects.all()
    serializer_class = User_Serializers

class Create_User(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = User_Serializers

class Del_User_of_List(DestroyAPIView):
    queryset = User.objects.all()
    serializer_class = User_Serializers

class Update_User_of_List(UpdateAPIView):
    queryset = User.objects.all()
    serializer_class = User_Serializers

class Detail_User_of_List(RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = User_Serializers
    
class Show_List_or_Create_User(ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = User_Serializers

class Detail_or_Update_or_Del_User_of_List(RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = User_Serializers



class Show_All_Order_List(ListAPIView):
    queryset = Order.objects.all()
    serializer_class = Order_Serializers

class Create_Order(CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = Order_Serializers

class Del_Order_of_List(DestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = Order_Serializers

class Update_Order_of_List(UpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = Order_Serializers

class Detail_Order_of_List(RetrieveAPIView):
    queryset = Order.objects.all()
    serializer_class = Order_Serializers
    
class Show_List_or_Create_Order(ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = Order_Serializers

class Detail_or_Update_or_Del_Order_of_List(RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = Order_Serializers