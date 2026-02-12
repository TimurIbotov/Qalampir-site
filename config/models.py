from django.db import models
from django.contrib.auth.models import User




# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255,unique=True,db_index=True, verbose_name='URL',null=True)
    content = models.TextField(blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE,null=True, related_name="posts")
    created_at = models.DateTimeField(auto_now_add=True,verbose_name='Опубликовано')
    photo = models.ImageField(upload_to='photos/%Y/%m/d/', blank=True)
    video = models.FileField(upload_to='videos/%Y/%m/%d/', blank=True, null=True, verbose_name='Видео')
    views = models.IntegerField(default=0,verbose_name='Кол-во просмотров')
    category = models.ForeignKey('Category',on_delete=models.PROTECT,null=True)

    def __str__(self):
        return self.title

# class Author(AbstractUser): # book's author
#     first_name = models.CharField(max_length=50)
#     # pasword = models.
#     def __str__(self):
#         return self.first_name

class Category(models.Model):
    title = models.CharField(max_length=100,db_index=True)
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name='URL', null=True)

    def __str__(self):
        return self.title