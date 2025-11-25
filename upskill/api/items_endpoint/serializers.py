from rest_framework import serializers
from upskill.models import Item


class ItemSerializer(serializers.ModelSerializer):
    added_by_username = serializers.CharField(source='added_by.username', read_only=True)
    updated_by_username = serializers.CharField(source='updated_by.username', read_only=True, allow_null=True)
    item_image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Item
        fields = '__all__'
        read_only_fields = ['item_created_at', 'item_updated_at', 'added_by', 'updated_by']
    
    def get_item_image_url(self, obj):
        """Return full URL for the image"""
        if obj.item_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.item_image.url)
            return obj.item_image.url
        return None

