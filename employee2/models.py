from django.db import models

# Create your models here.
class department(models.Model):
    name= models.CharField(max_length=100,null=False)
    location=models.CharField(max_length=100)
    def __str__(self):
        return self.name
class RolE(models.Model):
    name= models.CharField(max_length=100,null=False)
    def __str__(self):
        return self.name  
class Employee(models.Model):
    First_name= models.CharField(max_length=100,null=False)
    last_name= models.CharField(max_length=100,null=False)
    dept=models.ForeignKey(department,on_delete=models.CASCADE)
    salary=models.IntegerField(default=0)
    bonus=models.IntegerField(default=0)
    role= models.ForeignKey(RolE,on_delete=models.CASCADE)
    phone_num=models.IntegerField(max_length=10)
    hire_date= models.DateField()
    def __str__(self):
        return "%s %s %s"(self.First_name,self.last_name,self.phone_num)