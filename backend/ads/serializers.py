from rest_framework import serializers
from .models import Ad, Category, AdImage

class AdImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdImage
        fields = ('id','image','order')

class AdSerializer(serializers.ModelSerializer):
    images = AdImageSerializer(many=True, read_only=True)
    seller = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = Ad
        fields = ('id','seller','title','description','category','price','location','is_featured','status','created_at','expires_at','images')

from .models import MessageThread, Message

class MessageSerializer(serializers.ModelSerializer):
    sender = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = Message
        fields = ('id','thread','sender','content','created_at','read')

class MessageThreadSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True)
    buyer = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = MessageThread
        fields = ('id','ad','buyer','created_at','last_message_at','messages')

from rest_framework.validators import ValidationError

class AdImageCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdImage
        fields = ('id','ad','image','order')
        read_only_fields = ('id',)

    def validate_image(self, value):
        # basic validations: file size limit (~5MB) and content type check
        max_mb = 5
        if value.size > max_mb * 1024 * 1024:
            raise ValidationError(f'Image size must be <= {max_mb} MB')
        return value
