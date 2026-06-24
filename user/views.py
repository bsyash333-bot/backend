from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from.models import user
from.serializer import userserializer


@api_view(["POST"])
def user_post(request):
    email=request.data.get('email')
    number=request.data.get('number')
    a=len(number)
    password=request.data.get('password')
    confirm=request.data.get('confirm')
    if user.objects.filter(email=email).exists():
        return Response({"message":"email already exists"},status=status.HTTP_400_BAD_REQUEST)
    if a!=10:
        return Response({"message":"phone number is valide"},status=status.HTTP_400_BAD_REQUEST)
    if user.objects.filter(number=number).exists():
        return Response({'message':"number already exists"},status=status.HTTP_400_BAD_REQUEST)
    if password != confirm:
        return Response({"message":"password does not match"},status=status.HTTP_400_BAD_REQUEST)
    serializer=userserializer(data=request.data)
    if serializer .is_valid():
        serializer.save()
        return Response({"message":"data create successfully",'data':serializer.data},status=status.HTTP_201_CREATED)
    else:
        return Response({"message":serializer.error},status=status.HTTP_400_BAD_REQUEST)
    


@api_view(["GET"])
def user_get(request):
    a=user.objects.all()
    serializer=userserializer(a,many=True)
    return Response({"message":"data fectched successfully",'data':serializer.data},status=status.HTTP_200_OK)
    

@api_view(["POST"])
def create_post(request):
    email=request.data.get('email')
    password=request.data.get('password') 
    if user.objects.filter(email=email).exists():
        value=user.objects.filter(email=email).first()
        a=userserializer(value)
        if password == value.password:
            return Response({"message":"login successfuly",'data':a.data},status=status.HTTP_201_CREATED)
        else:
            return Response({"message":"invalid password"},status=status.HTTP_400_BAD_REQUEST)
    else:
        return Response({"message":"data dose not exists"},status=status.HTTP_400_BAD_REQUEST) 
    

@api_view(["PUT"])
def put_user(request,pk):
    a=user.objects.get(pk=pk)
    serializer=userserializer(a,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"data updated successfully",'data':serializer.data},status=status.HTTP_201_CREATED)
    else:
        return Response({"message":serializer.error},status=status.HTTP_400_BAD_REQUEST)
    


@api_view(["delete"])
def delete_user(request,pk):
    a=user.objects.get(pk=pk)
    a.delete
    return Response({"message":"delete successfully"},status=status.HTTP_204_NO_CONTENT)

@api_view(["GET"])
def get_user(request,pk):
    a=user.objects.get(pk=pk)
    serializer=userserializer(a)
    return Response({'message':'data fetched successfully','data':serializer.data},status=status.HTTP_200_OK)
 

