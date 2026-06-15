from django.db import models

# Create your models here.
class login(models.Model):
  userid=models.CharField(max_length=100,unique=True)
  password=models.CharField(max_length=100)
  usertype=models.CharField(max_length=50)
  status=models.CharField(max_length=70)

class register(models.Model):
  id=models.IntegerField(primary_key=True,auto_created=(1,1))
  enrollment=models.CharField(max_length=100)
  name=models.CharField(max_length=225)
  fname=models.CharField(max_length=225)
  mname=models.CharField(max_length=225)
  gender=models.CharField(max_length=20)
  address=models.CharField(max_length=400)
  course=models.CharField(max_length=200)
  year=models.IntegerField(max_length=20)
  branch=models.CharField(max_length=200)
  mobile=models.IntegerField(max_length=15)
  email=models.EmailField(max_length=100)
  password=models.CharField(max_length=100)
  New_file=models.ImageField(null=True)


class usm(models.Model):
  id=models.IntegerField(primary_key=True, auto_created=True)
  program=models.CharField(max_length=200)
  Branch=models.CharField(max_length=200)
  Year=models.IntegerField()
  subject=models.CharField(max_length=500)
  file_name=models.CharField(max_length=300)
  new_file=models.FileField(upload_to='myimage')

class assignment(models.Model):
  id=models.IntegerField(primary_key=True, auto_created=True)
  program=models.CharField(max_length=200)
  Branch=models.CharField(max_length=200)
  Year=models.IntegerField()
  subject=models.CharField(max_length=500)
  file_name=models.CharField(max_length=300)
  new_file=models.FileField(upload_to='myimage')
  
class lecture(models.Model):
  id=models.IntegerField(primary_key=True, auto_created=True)
  program=models.CharField(max_length=200)
  Branch=models.CharField(max_length=200)
  Year=models.IntegerField()
  subject=models.CharField(max_length=500)
  file_name=models.CharField(max_length=300)
  link=models.CharField(max_length=100)

class Complaint(models.Model):
  name=models.CharField(max_length=300)
  program=models.CharField(max_length=200)
  branch=models.CharField(max_length=300)
  contact_no=models.CharField(max_length=300)
  Email=models.EmailField(max_length=200)
  subject=models.CharField(max_length=500)
  comp=models.CharField(max_length=1000)
  status=models.CharField(max_length=50)
  reqdate=models.DateTimeField()

class Feedbacks(models.Model):
  name=models.CharField(max_length=300)
  program=models.CharField(max_length=200)
  branch=models.CharField(max_length=300)
  contact_no=models.CharField(max_length=300)
  email=models.EmailField(max_length=300)
  subject=models.CharField(max_length=500)
  feed=models.CharField(max_length=1000)
  status=models.CharField(max_length=50)
  reqdate=models.DateTimeField()

class ENQUIRY(models.Model):
  id=models.IntegerField(primary_key=True, auto_created=True)
  name=models.CharField(max_length=300)
  contact_no=models.CharField(max_length=15)
  email=models.EmailField(max_length=300)
  enquire=models.CharField(max_length=1000)
  Enqdate=models.CharField(max_length=50)

class noti(models.Model):
  id=models.IntegerField(primary_key=True,auto_created=True)
  notim=models.CharField(max_length=300)
  notidate=models.CharField(max_length=50)

  

  

   

  
  
  
     
     
     
     
     
     
     
   
