from django.shortcuts import render
from  .models import CarListData , showroomListData
from django.http import JsonResponse
from carDekho_App.serializers import CarSerializer , showroomListSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.views import APIView


#***********************************************Function based view************************************
# from django.http import HttpResponse
# import json

# Create car list function
# def car_list_view(request):
#     cars = CarListData.objects.all()  # model k anadr jitni field mane define kiya h v sb aayega
#     data = {
#         'cars':list(cars.values()) #  cars.values() -> iska mtlb  hota h cars ki dict milti h   or   list(cars.values()) -> isse hm us dict ko list m bdl lete h 
#     }
#     return JsonResponse(data)  # isse hme jo data milega uska format JSON m hoga

# # create particular car detail function
# def car_detail_view(request,pk):
#     getCar = CarListData.objects.get(pk=pk)  # car s data le rhe jb pk ki id same ho
#     data = {
#         'name':getCar.name,
#         'description':getCar.description,
#         'active':getCar.active
#     }   
#     # yha  pr ye dhyan dene vali bat ki age yhi model m 50 s jyafa field hote tb hm serialization ka use krte h
#     #return JsonResponse(data)
#     json_data = json.dumps(data)
#     return HttpResponse(json_data , content_type = 'application/json') 


# for car list function
@api_view(['GET','POST'])  
# bydefault ye GET man kr chalta h agr POST krna h to isme POST likhna pdega

def car_list_view(request):
    if request.method =="GET":
        car = CarListData.objects.all()
        serializer = CarSerializer(car , many = True)  # mera pass bahut sara data h isliye many = true kiya h
        return Response(serializer.data)
    
    if request.method =='POST':
        serializer = CarSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)


# particular car list function
@api_view(['GET','PUT','DELETE'])

def car_detail_view(request,pk):
    if request.method == "GET":
        # man lijiye hme asi car ki request ki gyi h jo hmare list m hi nhi h tb--------
        try:
            cars = CarListData.objects.get(pk=pk)
        except:
            return Response({'Error':'Car not found'},status=status.HTTP_404_NOT_FOUND)
        serializer = CarSerializer(cars)
        return Response(serializer.data)
    
    if request.method =='PUT':
        car = CarListData.objects.get(pk=pk)
        serializer = CarSerializer(car , data = request.data)  # agr yha car nhi lekhege to ye new object create kr dega 
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            # glti s glt data dal diya to status code bad request show hoga
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
    if request.method == 'DELETE':
        car = CarListData.objects.get(pk=pk)
        car.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



#*************************************************************************class based view***********************************

class Showroom_View(APIView):

    def get(self,request):
        showroom = showroomListData.objects.all()
        serializer = showroomListSerializer(showroom , many = True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = showroomListSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)
        

class Showroom_detail_View(APIView):
    def get(self,request,pk):
        try:
            showroom = showroomListData.objects.get(pk=pk)
        except showroomListData.DoesNotExist:
            return Response({'error':'Not found'})
        
        serilaizer = showroomListSerializer(showroom)
        return Response(serilaizer.data)

        
    def put(self,request,pk):
        showroom = showroomListData.objects.get(pk=pk)
        serializer = showroomListSerializer(showroom,data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)

    def delete(seld,request,pk):
        showroom = showroomListData.objects.get(pk=pk)
        showroom.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)