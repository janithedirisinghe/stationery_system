from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import StockTransaction, Item

@receiver(post_save, sender=StockTransaction)
def apply_stock_transaction(sender, instance: StockTransaction, created, **kwargs):
    """Apply stock changes when a StockTransaction is created.
    This keeps Item.quantity driven by transactions as a single source of truth
    when transactions are used to change stock.

    NOTE: approval flows should validate stock and create StockTransaction only
    when stock is sufficient for OUT transactions.
    """
    if not created:
        return

    item = instance.item
    qty = instance.quantity

    if instance.transaction_type == 'IN':
        item.quantity += qty
        item.save()
    elif instance.transaction_type == 'OUT':
        # Assume the caller validated that stock will not go negative.
        item.quantity = max(0, item.quantity - qty)
        item.save()
    elif instance.transaction_type == 'ADJ':
        # ADJ will be treated as absolute change in quantity (signed qty expected)
        # but our form uses PositiveIntegerField, so interpret ADJ as increase here.
        item.quantity += qty
        item.save()
