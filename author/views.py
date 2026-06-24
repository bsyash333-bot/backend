from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from.models import author
from.serializer import authorserializer

@api_view(["POST"])
def user_post(request):
    serializer=authorserializer(data=request.data)
    if serializer .is_valid():
        serializer.save()
        return Response({"message":"data create successfully",'data':serializer.data},status=status.HTTP_201_CREATED)
    else:
        return Response({"message":serializer.error},status=status.HTTP_400_BAD_REQUEST)
    
    
@api_view(["GET"])
def user_get(request):
     a=author.objects.all()
     serializer=authorserializer(a,many=True)
     return Response({"message":"data fectched successfully",'data':serializer.data},status=status.HTTP_200_OK)


@api_view(["PUT"])
def user_put(request,pk):
    a=author.objects.get(pk=pk)
    serializer=authorserializer(a,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"data updated successfully",'data':serializer.data},status=status.HTTP_201_CREATED)
    else:
        return Response({"message":serializer.error},status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['DELETE']) 
def user_delete(request,pk):
    a=author.objects.get(pk=pk)
    a.delete()
    return Response({"message":"delete successfully"},status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
def get(request,pk):
    a=author.objects.get(pk=pk)
    serializer=authorserializer(a)
    return Response({'message':'data fetched successfully','data':serializer.data},status=status.HTTP_200_OK)
 

