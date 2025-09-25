from rest_framework.serializers import ModelSerializer
from .models import Order,User

class Order_Serializers(ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'

class User_Serializers(ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'