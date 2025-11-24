from django.urls import path
from accounts import views as aviews

urlpatterns = [
    path('hr_dashboard/',aviews.hr_dashboard,name='hr_dashboard'),
    path('admin_dashboard/',aviews.admin_dashboard,name="admin_dashboard"),
    path('viewdata/',aviews.viewdata,name="viewdata"),
    path('updatedata/',aviews.updatedata,name="updatedata"),
    
    
]