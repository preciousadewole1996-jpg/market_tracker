from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class Market(models.Model):
    name = models.CharField(max_length=120, unique=True)
    location = models.CharField(max_length=150)
    market_day = models.CharField(max_length=50, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class CommodityRecord(models.Model):
    market = models.ForeignKey(
        Market,
        on_delete=models.CASCADE,
        related_name="commodity_records",
    )
    item_name = models.CharField(max_length=120)
    unit = models.CharField(max_length=40)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    recorded_date = models.DateField(default=timezone.now)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-recorded_date", "-id"]

    def clean(self) -> None:
        super().clean()
        if self.price is not None and self.price <= Decimal("0.00"):
            raise ValidationError({"price": "Price must be greater than zero."})

    def __str__(self) -> str:
        return f"{self.item_name} ({self.market.name}) - {self.price}"