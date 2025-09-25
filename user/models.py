from django.db import models

# Create your models here.

class User(models.Model):
    name = models.CharField()
    pers_id = models.IntegerField()
    phone_number = models.IntegerField()
    pers_code = models.IntegerField()
    book = models.ManyToManyField('book.Book',related_name='my_book',blank=True)

class Order(models.Model):
    user = models.ForeignKey(User,on_delete=models.PROTECT)
    order_num = models.IntegerField()
    create_at = models.DateTimeField(auto_now_add=True)
    book = models.ManyToManyField('book.Book',related_name='order_books')
    total_price = models.IntegerField()
    payment_code = models.IntegerField()