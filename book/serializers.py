from rest_framework.serializers import ModelSerializer
from .models import Auther,Publisher,Translater,Category,Narrator,Book

class Auther_Serializers(ModelSerializer):
    class Meta:
        model = Auther
        fields = '__all__'

class Publisher_Serializers(ModelSerializer):
    class Meta:
        model = Publisher
        fields = '__all__'

class Translater_Serializers(ModelSerializer):
    class Meta:
        model = Translater
        fields = '__all__'

class Category_Serializers(ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class Narrator_Serializers(ModelSerializer):
    class Meta:
        model = Narrator
        fields = '__all__'

class Book_Serializers(ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'