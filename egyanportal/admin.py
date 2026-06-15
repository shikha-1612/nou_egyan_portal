from django.contrib import admin
from .models import login
from .models import register
from .models import usm
from .models import assignment
from .models import lecture 
from .models import Complaint
from .models import Feedbacks
from .models import ENQUIRY
from .models import noti




# Register your models here.
admin.site.register(login)
admin.site.register(register)
admin.site.register(usm)
admin.site.register(assignment)
admin.site.register(lecture)
admin.site.register(Complaint)
admin.site.register(Feedbacks)
admin.site.register(noti)

