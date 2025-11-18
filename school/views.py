# from django.http import HttpResponse
# from django.shortcuts import render

# # Create your views here.
# def index(request):
#     return render(request, "Home/index.html")

# from django.http import HttpResponse
# from django.shortcuts import render
# from django.http import JsonResponse
# from .models import Notification


# def index(request):
#     return render(request, "authentication/login.html")

# def dashboard(request):
#     unread_notification = Notification.objects.filter(user=request.user, is_read=False)
#     unread_notification_count = unread_notification.count()
#     return render(request, "students/student-dashboard.html")



# def mark_notification_as_read(request):
#     if request.method == 'POST':
#         notification = Notification.objects.filter(user=request.user, is_read=False)
#         notification.update(is_read=True)
#         return JsonResponse({'status': 'success'})
#     return HttpResponseForbidden()

# def clear_all_notification(request):
#     if request.method == "POST":
#         notification = Notification.objects.filter(user=request.user)
#         notification.delete()
#         return JsonResponse({'status': 'success'})
#     return HttpResponseForbidden

from django.http import HttpResponseForbidden, JsonResponse
from django.shortcuts import render
from .models import Notification
from django.contrib.auth.decorators import login_required

def index(request):
    return render(request, "authentication/login.html")


@login_required
def dashboard(request):
    unread_notification = Notification.objects.filter(user=request.user, is_read=False)
    unread_notification_count = unread_notification.count()
    
    return render(request, "students/student-dashboard.html", {
        "unread_count": unread_notification_count
    })


@login_required
def mark_notifications_as_read(request):
    if request.method == 'POST':
        Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
        return JsonResponse({'status': 'success'})
    
    return HttpResponseForbidden()


@login_required
def clear_all_notifications(request):
    if request.method == "POST":
        Notification.objects.filter(user=request.user).delete()
        return JsonResponse({'status': 'success'})
    
    return HttpResponseForbidden()
