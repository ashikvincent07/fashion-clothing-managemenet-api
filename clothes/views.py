from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication, permissions

from django.contrib.auth.models import User

from clothes.models import Cloth
from clothes.serializers import ClothSerializer, UserSerializer

class SignupView(APIView):

    def post(self, request, *args, **kwargs):

        data = request.data

        serializer_instance = UserSerializer(data=data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            User.objects.create_user(**cleaned_data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        

class ClothCreateListView(APIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):

        data = request.data

        serializer_instance = ClothSerializer(data=data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            Cloth.objects.create(**cleaned_data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        

    def get(self, request, *args, **kwargs):

        qs = Cloth.objects.all()

        serializer_instance = ClothSerializer(qs, many=True)

        return Response(data=serializer_instance.data)



class ClothRetrieveUpdateView(APIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        qs = Cloth.objects.get(id=id)

        serializer_instance = ClothSerializer(qs)

        return Response(data=serializer_instance.data)


    def put(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        data = request.data

        serializer_instance = ClothSerializer(data=data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            Cloth.objects.filter(id=id).update(**cleaned_data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)



class ClothDeleteView(APIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAdminUser]

    def delete(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        qs = Cloth.objects.get(id=id)

        name = qs.name

        qs.delete()

        return Response({"message":f"{name} deleted"})







