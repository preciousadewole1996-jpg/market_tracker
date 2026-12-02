from django.contrib import messages
from django.db.models import Avg, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CommodityRecordForm, MarketForm
from .models import CommodityRecord, Market


def record_list(request):
    query = request.GET.get("q", "").strip()
    selected_market = request.GET.get("market", "").strip()

    records = CommodityRecord.objects.select_related("market").all()
    if query:
        records = records.filter(
            Q(item_name__icontains=query)
            | Q(notes__icontains=query)
            | Q(market__name__icontains=query)
        )
    if selected_market.isdigit():
        records = records.filter(market_id=int(selected_market))

    summary_avg = records.aggregate(avg_price=Avg("price"))["avg_price"]
    markets = Market.objects.all()

    return render(
        request,
        "inventory/record_list.html",
        {
            "records": records,
            "markets": markets,
            "query": query,
            "selected_market": selected_market,
            "average_price": summary_avg,
        },
    )


def record_detail(request, pk: int):
    record = get_object_or_404(CommodityRecord.objects.select_related("market"), pk=pk)
    return render(request, "inventory/record_detail.html", {"record": record})


def record_create(request):
    if request.method == "POST":
        form = CommodityRecordForm(request.POST)
        if form.is_valid():
            record = form.save()
            messages.success(request, f"Created record for '{record.item_name}'.")
            return redirect("inventory:record_detail", pk=record.pk)
        messages.error(request, "Please fix the errors below.")
    else:
        form = CommodityRecordForm()

    return render(
        request,
        "inventory/record_form.html",
        {"form": form, "page_title": "Add Commodity Record", "submit_label": "Create Record"},
    )


def record_update(request, pk: int):
    record = get_object_or_404(CommodityRecord, pk=pk)
    if request.method == "POST":
        form = CommodityRecordForm(request.POST, instance=record)
        if form.is_valid():
            updated = form.save()
            messages.success(request, f"Updated record for '{updated.item_name}'.")
            return redirect("inventory:record_detail", pk=updated.pk)
        messages.error(request, "Please fix the errors below.")
    else:
        form = CommodityRecordForm(instance=record)

    return render(
        request,
        "inventory/record_form.html",
        {
            "form": form,
            "record": record,
            "page_title": "Edit Commodity Record",
            "submit_label": "Save Changes",
        },
    )


def record_delete(request, pk: int):
    record = get_object_or_404(CommodityRecord, pk=pk)
    if request.method == "POST":
        item_name = record.item_name
        record.delete()
        messages.success(request, f"Deleted record for '{item_name}'.")
        return redirect("inventory:record_list")

    return render(request, "inventory/record_confirm_delete.html", {"record": record})


def market_create(request):
    if request.method == "POST":
        form = MarketForm(request.POST)
        if form.is_valid():
            market = form.save()
            messages.success(request, f"Added market '{market.name}'.")
            return redirect("inventory:record_list")
        messages.error(request, "Please fix the errors below.")
    else:
        form = MarketForm()

    return render(request, "inventory/market_form.html", {"form": form})