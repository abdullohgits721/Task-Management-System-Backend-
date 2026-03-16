from rest_framework.serializers import Serializer, ModelSerializer, CharField, PrimaryKeyRelatedField
from rest_framework.exceptions import ValidationError
from django.contrib.auth import authenticate
from .models import User, Task

class RegisterSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'password', 'avatar', 'phone_number', 'birth_date']
    
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user
    
class LoginSerializer(Serializer):
    username = CharField()
    password = CharField()
    
    def validate(self, attrs):
        user = authenticate(username=attrs['username'], password=attrs['password'])
        if not user:
            raise ValidationError("Username or Password is incorrect!")
        attrs['user'] = user
        return attrs

class TaskSerializer(ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'is_completed', 'created_at', 'owner']
  
class UserSerializer(ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True) 

    class Meta:
        model = User
        fields = ['id','first_name', 'last_name', 'tasks']      
        

{
    "first_name":"Alex",
    "last_name":"Mercer",
    "username":"Alex123",
    "email":"alexmercer11@gmail.com",
    "password":"mercer123",
    "phone_number":"+998901234567",
    "birth_date":"2000-08-02"
}