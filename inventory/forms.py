from django import forms

from .models import CommodityRecord, Market


class MarketForm(forms.ModelForm):
    class Meta:
        model = Market
        fields = ["name", "location", "market_day"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "required": True}),
            "location": forms.TextInput(attrs={"class": "form-control", "required": True}),
            "market_day": forms.TextInput(attrs={"class": "form-control"}),
        }


class CommodityRecordForm(forms.ModelForm):
    class Meta:
        model = CommodityRecord
        fields = ["market", "item_name", "unit", "price", "recorded_date", "notes"]
        widgets = {
            "market": forms.Select(attrs={"class": "form-select", "required": True}),
            "item_name": forms.TextInput(attrs={"class": "form-control", "required": True}),
            "unit": forms.TextInput(attrs={"class": "form-control", "required": True}),
            "price": forms.NumberInput(
                attrs={"class": "form-control", "step": "0.01", "min": "0.01", "required": True}
            ),
            "recorded_date": forms.DateInput(
                attrs={"class": "form-control", "type": "date", "required": True}
            ),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }