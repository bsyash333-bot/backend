from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from. models import book
from.serializer import bookserializer,BookAuthor


@api_view(["POST"])
def user_post(request):
    serializer=bookserializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"data create successfully",'data':serializer.data},status=status.HTTP_201_CREATED)
    else:
        return Response({"message":serializer.errors},status=status.HTTP_400_BAD_REQUEST)
    
        
@api_view(["GET"]) 
def user_get(request):
    a=book.objects.all()
    serializer=bookserializer(a,many=True)
    return Response({"message":"data fectched successfully",'data':serializer.data},status=status.HTTP_200_OK)

@api_view(["PUT"])
def user_put(request,pk):
    a=book.objects.get(pk=pk)
    serializer=bookserializer(a,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"data updated successfully",'data':serializer.data},status=status.HTTP_201_CREATED)
    else:
        return Response({"message":serializer.errors},status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE']) 
def user_delete(request,pk):
    a=book.objects.get(pk=pk)
    a.delete()
    return Response({"message":"delete successfully"},status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
def get_book(request,pk):
     a=book.objects.get(pk=pk)
     serializer=bookserializer(a)
     return Response({'message':'data fetched successfully','data':serializer.data},status=status.HTTP_200_OK)

 
@api_view(['GET'])
def get_author(request):
    name=request.query_params.get("author")
    value=book.objects.all()
    if name:
        value=value.filter(author__exact=name)
    serializer=BookAuthor(value,many=True)
    return Response({"message":"data fetched successfully","data":serializer.data},status=status.HTTP_200_OK)

@api_view(['GET'])
def get_published(request):
    value=book.objects.all()
    value=value.filter(published_date__year=2026)
    serializer=BookAuthor(value,many=True)
    return Response({"message":"data fetched successfully","data":serializer.data},status=status.HTTP_200_OK)


@api_view(["GET"])
def get_price(request):
    value=book.objects.all()
    value=value.filter(price__gt=300)
    serializer=BookAuthor(value,many=True)
    return Response({"message":'data fetched successfully',"data":serializer.data},status=status.HTTP_200_OK)

@api_view(["GET"])
def get_range(request):
    value=book.objects.all()
    value=value.filter(price__range=(200,300))
    serializer=BookAuthor(value,many=True)
    return Response({"message":"data fetched successfully","data":serializer.data},status=status.HTTP_200_OK)



@api_view(["GET"])
def get_title(request):
    value=book.objects.all()
    value=value.filter(tittle__exact='topic')   
    serializer=BookAuthor(value,many=True)
    return Response({"message":"data fetched successfuly","data":serializer.data},status=status.HTTP_200_OK)




    

 


      
    