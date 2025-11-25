from django.db import models
from upskill.models import AuthUser


class Item(models.Model):
    item_name = models.CharField(max_length=255)
    item_description = models.TextField()
    item_price = models.DecimalField(max_digits=10, decimal_places=2)
    item_quantity = models.IntegerField()
    item_image = models.ImageField(upload_to='items/', blank=True, null=True)
    item_status = models.CharField(max_length=255, default='active')
    item_created_at = models.DateTimeField(auto_now_add=True)
    item_updated_at = models.DateTimeField(auto_now=True)
    added_by = models.ForeignKey(AuthUser, on_delete=models.CASCADE, related_name='items_added')
    updated_by = models.ForeignKey(AuthUser, on_delete=models.CASCADE, related_name='items_updated', blank=True, null=True)

    class Meta:
        db_table = 'items'
        ordering = ['-item_created_at']
    
    def __str__(self):
        return self.item_name
