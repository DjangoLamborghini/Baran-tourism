from django.contrib import admin
from .models import (
    Destination, Ticket, Offer, Service,
    AlbumImage, Visa, Hotel, Bus
)

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "airline_partner", "created_at")
    search_fields = ("title", "location")


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "airline_partner", "is_permanent")
    search_fields = ("title", "location")


@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ("title", "airline_partner", "price", "created_at")
    search_fields = ("title",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")


@admin.register(AlbumImage)
class AlbumImageAdmin(admin.ModelAdmin):
    list_display = ("title", "uploaded_at")


@admin.register(Visa)
class VisaAdmin(admin.ModelAdmin):
    list_display = ("title", "price", "created_at")


@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ("title", "country", "city", "created_at")


@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ("title", "destination", "departure_date", "cost", "created_at")
