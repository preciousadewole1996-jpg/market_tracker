from decimal import Decimal

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import CommodityRecord, Market


class CommodityCrudTests(TestCase):
    def setUp(self):
        self.market = Market.objects.create(
            name="Central Market",
            location="Downtown",
        )
        self.record = CommodityRecord.objects.create(
            market=self.market,
            item_name="Maize",
            unit="bag",
            price=Decimal("45.00"),
            recorded_date=timezone.now().date(),
        )

    def test_list_and_search_records(self):
        response = self.client.get(reverse("inventory:record_list"), {"q": "Maize"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Maize")

    def test_create_record(self):
        response = self.client.post(
            reverse("inventory:record_create"),
            {
                "market": self.market.id,
                "item_name": "Rice",
                "unit": "kg",
                "price": "2.50",
                "recorded_date": str(timezone.now().date()),
                "notes": "Local grain",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(CommodityRecord.objects.filter(item_name="Rice").exists())

    def test_update_record(self):
        response = self.client.post(
            reverse("inventory:record_update", args=[self.record.pk]),
            {
                "market": self.market.id,
                "item_name": "Maize",
                "unit": "bag",
                "price": "48.50",
                "recorded_date": str(self.record.recorded_date),
                "notes": "Updated price",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.record.refresh_from_db()
        self.assertEqual(self.record.price, Decimal("48.50"))

    def test_delete_record(self):
        response = self.client.post(
            reverse("inventory:record_delete", args=[self.record.pk])
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(CommodityRecord.objects.filter(pk=self.record.pk).exists())