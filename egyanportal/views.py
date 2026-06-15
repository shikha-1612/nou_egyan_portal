from django.shortcuts import render,redirect,HttpResponse
from django.views.decorators.cache import cache_control
from .models import register
from django.contrib import messages
from .models import login,usm,assignment
from .models import Complaint,Feedbacks,ENQUIRY,lecture,noti
from django.utils import timezone

# Create your views here.
from django.core.mail import send_mail

#===============================All Method for templates==================================================
def layout(request):
  return render(request,'layout.html')#'' root directory show 

def home(request):
  return render(request,'home.html')

def homelogin(request):
  return render(request,'homelogin.html')

def services(request):
  return render(request,'services.html')

def courses(request):
  return render(request,'courses.html')

def study(request):
  return render(request,'study.html')

def contact(request):
  return render(request,'contact.html')

def about(request):
  return render(request,'about.html')

def reg(request):
  return render(request,'register.html')

def dashboard(request):
  return render(request,'dashboard.html')

def maintain(request):
  return render(request,'maintain.html')



#===============================All Method for templates==================================================

#===============================All Save Method=======================================================

def save(request):
  enrollment=request.POST['enrollment']
  name=request.POST['name']
  fname=request.POST['fname']
  mname=request.POST['mname']
  gender=request.POST['gender']
  address=request.POST['address']
  course=request.POST['course']
  year=request.POST['year']
  branch=request.POST['branch']
  mobile=request.POST['mobile']
  email=request.POST['email']
  password=request.POST['password']
  usertype='student'
  status='N'
  a=register(enrollment=enrollment,name=name,fname=fname,mname=mname,gender=gender,address=address,course=course,year=year,branch=branch,mobile=mobile,email=email,password=password)
  b=login(userid=email,password=password,usertype=usertype,status=status)
  a.save()
  b.save()
  messages.success(request,'You data have been submitted')
  return render(request,'register.html')

def Compliantsave(request,id):
  sg=register.objects.get(pk=id)
  subject=request.POST['subject']
  comp=request.POST['comp']
  status='Pending'
  reqdate=timezone.now()
  ak=Complaint(name=sg.name,program=sg.course,branch=sg.branch,contact_no=sg.mobile,Email=sg.email,subject=subject,comp=comp,reqdate=reqdate,status=status)
  ak.save()
  messages.success(request,'Compliant Successfully saved')
  return redirect('compliant')
   
def feedsave(request, id):
    if 'userid' in request.session:
        fs = register.objects.get(email=request.session['userid'])
        subject = request.POST['subject']
        feed = request.POST['feed']
        status = 'Pending'
        reqdate = timezone.now()
        fs = Feedbacks(name=fs.name, program=fs.course, branch=fs.branch, contact_no=fs.mobile, email=fs.email, subject=subject, feed=feed, status=status, reqdate=reqdate)
        fs.save()
        messages.success(request, 'Feedback submitted successfully!')
        return redirect('feedback')

def usmsave(request):
  program=request.POST['program']
  Branch=request.POST['Branch']
  Year=request.POST['Year']
  subject=request.POST['subject']
  file_name=request.POST['file_name']
  new_file=request.FILES['new_file']
  sv=usm(program=program,Branch=Branch,Year=Year,subject=subject,file_name=file_name,new_file=new_file)
  sv.save()
  messages.success(request,'Study Material Successfully Save')
  return redirect('uploadstudy')

def assignsave(request):
  program=request.POST['program']
  Branch=request.POST['Branch']
  Year=request.POST['Year']
  subject=request.POST['subject']
  file_name=request.POST['file_name']
  new_file=request.FILES['new_file']
  sa=assignment(program=program,Branch=Branch,Year=Year,subject=subject,file_name=file_name,new_file=new_file)
  sa.save()
  messages.success(request,'Assignment Successfully Uploaded')
  return redirect('uploadassign')

def lecturesave(request):
  program=request.POST['program']
  Branch=request.POST['Branch']
  Year=request.POST['Year']
  subject=request.POST['subject']
  file_name=request.POST['file_name']
  link=request.POST['link']
  sl=lecture(program=program,Branch=Branch,Year=Year,subject=subject,file_name=file_name,link=link)
  sl.save()
  messages.success(request,'Lecture Successfully Uploaded')
  return redirect('uploadlectures')

#===============================All Save Method=======================================================

def logcode(request):
  if request.method=='POST':
    userid=request.POST['userid']
    password=request.POST['password']
    usertype=request.POST['usertype']
    ad=login.objects.filter(userid=userid,password=password).first()#atleast one record
    if ad:
      if ad.usertype=='student' and usertype=='student':
         request.session['userid']=userid
         return redirect('studenthome')
      elif ad.usertype=="admin" and usertype=="admin":
        request.session['adminid']=userid
        return redirect('adminzone')   
      else:   
        messages.success(request,'Invalid User')
        return redirect('homelogin')
    
    else:
      messages.success(request,'Invalid User')
      return redirect('homelogin')
    

def showdata(request):
  if 'adminid' in request.session:
    show=register.objects.all()
    return render(request,'showdata.html',{'Show':show})
  else:
      return redirect('homelogin')
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def studenthome(request):
  if 'userid' in request.session:
    SS=register.objects.count()
    LL=lecture.objects.count()
    AA=assignment.objects.count()
    notifi=noti.objects.all()
    NOTI=noti.objects.count()
    return render(request,'studenthome.html',{'NOT':notifi,'SS':SS,'LL':LL,'AA':AA,'NOTI':NOTI})
  else:
    return redirect('homelogin')

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def material(request):
  if 'userid' in request.session:
    papa=usm.objects.all()  
    return render(request,'material.html',{'Papa':papa})
  else:
    return redirect('homelogin')

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def assign(request):
  if 'userid' in request.session:
    p=assignment.objects.all()
    return render(request,'assign.html',{'PAPA':p})
      
  else:
      return redirect('homelogin')
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def compliant(request):
  if 'userid' in request.session:
    sh=register.objects.all()
    return render(request,'compliant.html',{'SHOW':sh})
  else:
      return redirect('homelogin')
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def feedback(request):
  if 'userid' in request.session:
    f=Feedbacks.objects.all()
    return render(request,'feedback.html',{'F':f})    
  else:
      return redirect('homelogin')
  
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def lectures(request):
  if 'userid' in request.session:
    lect=lecture.objects.all()
    return render(request,'lectures.html',{'Lecture':lect})
       
  else:
    return redirect('homelogin')
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def adminhome(request):
  if 'adminid' in request.session:
    allstud=register.objects.count()
    lt=lecture.objects.count()
    aa=assignment.objects.count()
    cp=Complaint.objects.count()
    allfd=Feedbacks.objects.count()
    alleq=ENQUIRY.objects.count()
    return render(request,'adminhome.html',{'allstud':allstud ,'lt':lt,'aa':aa,'cp':cp,'allfd':allfd,'alleq':alleq})
  else:
    return redirect('homelogin') 
   
def uploadstudy(request):
  if 'adminid' in request.session:
    stu=usm.objects.all()
    return render(request,'uploadstudy.html',{'STU':stu}) 
       
  else:
    return redirect('homelogin')


def uploadlectures(request):
  if 'adminid' in request.session:
    UP=lecture.objects.all()
    return render(request,'uploadlectures.html',{'UP':UP})
  else:
    return redirect('homelogin')
   

def uploadassign(request):
  if 'adminid' in request.session:
    ASS=assignment.objects.all()
    return render(request,'uploadassign.html',{'assig':ASS}) 
    
  else:
    return redirect('homelogin')

def enquiree(request):
   if 'adminid' in request.session:
    ENQ=ENQUIRY.objects.all()
    return render(request,'enquiree.html',{'EE':ENQ})
   else:
    return redirect('homelogin')

def viewfeedbacks(request):
  if 'adminid' in request.session:
    FEED=Feedbacks.objects.all()
    return render(request,'viewfeedbacks.html',{'ff':FEED})
  else:
    return redirect('homelogin')

def viewcompliant(request):
  if 'adminid' in request.session:
    C=Complaint.objects.all()
    return render(request,'viewcompliant.html',{'COMP':C})
  else:
    return redirect('homelogin')

def notification(request):
  if 'adminid' in request.session:
    return render(request,'notification.html')
  else:
    return redirect('homelogin')

def enquiresave(request):
  name=request.POST['name']
  contact_no=request.POST['contact_no']
  email=request.POST['email']
  enquire=request.POST['enquire']
  Enqdate=timezone.now()
  e=ENQUIRY(name=name,contact_no=contact_no,email=email,enquire=enquire,Enqdate=Enqdate)
  e.save()
  messages.success(request,'Enquiry Saved')
  return redirect('contact')


def notisave(request):
  notim=request.POST['notim']
  notidate=timezone.now() 
  ns=noti(notim=notim,notidate=notidate)
  ns.save()
  return redirect('notification')
#=============================delete usm =======================
def deleteUsm(request,id):
  usd=usm.objects.get(pk=id)
  usd.delete()
  return redirect('uploadstudy')
def deleteassign(request,id):
  ad=assignment.objects.get(pk=id)
  ad.delete()
  return redirect('uploadassign')

def deleteuser(request,id):
  duser=register.objects.get(pk=id)
  duser.delete()
  return redirect('showdata')

def updatedata(request,id):
  qw=register.objects.get(pk=id)
  return render(request,'updatedata.html',{'qw':qw})

def updateform(request):
  if request.method=='POST':
    enrollment=request.POST['enrollment']
    name=request.POST['name']
    fname=request.POST['fname']
    mname=request.POST['mname']
    gender=request.POST['gender']
    address=request.POST['address']
    course=request.POST['course']
    year=request.POST['year']
    branch=request.POST['branch']
    mobile=request.POST['mobile']
    email=request.POST['email']
    password=request.POST['password']
    a=register(enrollment=enrollment,name=name,fname=fname,mname=mname,gender=gender,address=address,course=course,year=year,branch=branch,mobile=mobile,email=email,password=password)
    a.save()
    return redirect('showdata')

def deletelect(request,id):
  DL=lecture.objects.get(pk=id)
  DL.delete()
  return redirect('uploadlectures')

#=============================delete usm =======================
def logout(request):
  request.session.flush()
  return redirect('homelogin')

def updateprofile(request):
  if 'userid' in request.session:
    user_email=request.session.get('userid')
    user=register.objects.filter(email=user_email).first()
    co={'uee':user}
    return render(request,'updateprofile.html',co)   
  else:
    return redirect('homelogin')

def updatepro(request):
  user_email=request.session.get('userid')
  user=register.objects.filter(email=user_email).first()
  con={'ue':user}
  return render(request,'updatepro.html',con)

def upsave(request):
  if request.method=='POST':
    user_email=request.session.get('userid')
    user=register.objects.filter(email=user_email).first()
    if user:
      user.enrollment=request.POST['enrollment']
      user.name=request.POST['name']
      user.fname=request.POST['fname']
      user.mname=request.POST['mname']
      user.gender=request.POST['gender']
      user.address=request.POST['address']
      user.course=request.POST['course']
      user.year=request.POST['year']
      user.branch=request.POST['branch']
      user.mobile=request.POST['mobile']
      user.email=request.POST['email']
      user.password=request.POST['password']

      if 'New_file' in request.FILES:
        user.New_file=request.FILES['New_file']
      user.save()
      return redirect('updateprofile')

    else:
      return redirect('updateprofile')


def save_view(request):
    if request.method == 'POST':
        # Extract form data
        enrollment = request.POST.get('enrollment')
        name = request.POST.get('name')
        fname = request.POST.get('fname')
        mname = request.POST.get('mname')
        gender = request.POST.get('gender')
        address = request.POST.get('address')
        course = request.POST.get('course')
        branch = request.POST.get('branch')
        year = request.POST.get('year')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        password = request.POST.get('password')
        usertype='student'
        status='N'
        a=register(enrollment=enrollment,name=name,fname=fname,mname=mname,gender=gender,address=address,course=course,year=year,branch=branch,mobile=mobile,email=email,password=password)
        b=login(userid=email,password=password,usertype=usertype,status=status)
        a.save()
        b.save()

        # Prepare email content
        subject = 'Registration Confirmation'
        message = f'''

Dear {name},

We are pleased to inform you that your registration has been successfully completed. Below are your account details for accessing our platform:
User ID: {email}
Password: {password}

Please keep these credentials secure and confidential. You can log in to your account using above details.Should you encounter any issues or have any questions, do not hesitate to contact our support team at nouegyanhelp@gmail.com or [+91 7080102007].
Thank you for choosing NOU e-Gyan PORTAL(A Concept by Nalanda Open University).

Best regards,
Team NOU e-Gyan PORTAL,
nouegyanhelp@gmail.com
+91 7080102007
'''
        from_email = 'shikhachowdhary979@gmail.com'
        recipient_list = [email]

        # Send email
        send_mail(subject, message, from_email, recipient_list)

        # Add success message and redirect
        messages.success(request, 'Registration successfully done! Please check your email for confirmation.')
        return render(request,'register.html')# Replace with your success URL

    return render(request,'register.html')
