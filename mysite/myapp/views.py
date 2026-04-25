from django.shortcuts import render
from django.http import HttpResponse
from .models import ChatRoom,ChatMessage
# Create your views here.
def index(request):
    chatrooms = ChatRoom.objects.all()
    return render(request,'myapp/index.html',{'chatrooms':chatrooms})

def chatroom(request,slug):
    chatroom = ChatRoom.objects.get(slug=slug)
    messages = ChatMessage.objects.filter(room=chatroom)
    return render(request,'myapp/rooms.html',{'chatroom':chatroom,'messages':messages})