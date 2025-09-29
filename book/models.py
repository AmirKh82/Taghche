from django.db import models
from user.models import User , Order
# Create your models here.

class Category(models.Model):
    title = models.CharField(max_length=20)
    category_code = models.IntegerField()

    def __str__(self):
        return self.title

class Auther(models.Model):
    name = models.CharField(max_length=20)
    book_list = models.ManyToManyField('Book',related_name='my_auther')
    auther_code = models.IntegerField()

    def __str__(self):
        return self.name
    
class Publisher(models.Model):
    name = models.CharField(max_length=20)
    address = models.TextField()
    post_code = models.IntegerField()
    book_list = models.ManyToManyField('Book',related_name='my_publisher')
    phone = models.IntegerField()
    publisher_code = models.IntegerField()

    def __str__(self):
        return self.name
    
class Translater(models.Model):
    name = models.CharField(max_length=20)
    address = models.TextField(null=True,blank=True)
    post_code = models.IntegerField(null=True,blank=True)
    book_list = models.ManyToManyField('Book',related_name='my_translater')
    phone = models.IntegerField()
    tarnslater_code = models.IntegerField()

class Narrator(models.Model):
    name = models.CharField(max_length=20)
    address = models.TextField(null=True,blank=True)
    post_code = models.IntegerField(null=True,blank=True)
    book_list = models.ManyToManyField('Book',related_name='my_narrator')
    phone = models.IntegerField()
    narrator_code = models.IntegerField()

class Book(models.Model):
    name = models.CharField(max_length=20)
    user = models.ManyToManyField(User,related_name='my_user',blank=True)
    category = models.ForeignKey(Category,on_delete=models.PROTECT)
    summary = models.TextField()
    type = models.CharField(max_length=20,
    choices=[
    ('PDF', 'pdf'),
    ('MP3', 'mp3'),
    ])
    pdf_file = models.FileField()
    mp3_file = models.FileField(null=True,blank=True)
    narrator =  models.ManyToManyField(Narrator,blank=True)
    auther = models.ManyToManyField(Auther,blank=True)
    publisher = models.ManyToManyField(Publisher,blank=True)
    translater = models.ManyToManyField(Translater,blank=True)
    price = models.IntegerField()
    order = models.ManyToManyField(Order,related_name='order',blank=True)
    publish_at = models.DateField(auto_now_add=True)
    amount = models.IntegerField()
    book_code = models.IntegerField()
    status = models.BooleanField()
    # wait_list = models.ManyToManyField(User,related_name='my_user_extra',blank=True)