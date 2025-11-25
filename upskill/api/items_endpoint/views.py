from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from drf_spectacular.utils import extend_schema
from upskill.models import Item, AuthUser
from .serializers import ItemSerializer


@extend_schema(tags=['Items'])
class ItemViewSet(viewsets.ModelViewSet):
    """
    API endpoints for managing items
    """
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Get AuthUser instance from the logged-in user
        auth_user = AuthUser.objects.get(id=request.user.id)
        
        # Automatically set added_by to current user
        serializer.save(added_by=auth_user, updated_by=auth_user)
        
        return Response({
            'success': True,
            'message': 'Item created successfully',
            'data': serializer.data
        }, status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        
        # Get AuthUser instance from the logged-in user
        auth_user = AuthUser.objects.get(id=request.user.id)
        
        # Automatically update updated_by to current user
        serializer.save(updated_by=auth_user)
        
        return Response({
            'success': True,
            'message': 'Item updated successfully',
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    
    def partial_update(self, request, *args, **kwargs):
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        
        return Response({
            'success': True,
            'message': 'Item deleted successfully'
        }, status=status.HTTP_200_OK)

