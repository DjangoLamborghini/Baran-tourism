from django.shortcuts import render, get_object_or_404
from .models import Destination, Ticket, AlbumImage, Offer, Service, Visa, Hotel, Bus
from django_ratelimit.decorators import ratelimit



@ratelimit(key='ip', rate='69/m', block=True)
def home(request):
    destinations = Destination.objects.all().order_by('-created_at')[:6]
    tickets = Ticket.objects.all().order_by('-created_at')[:6]
    album = AlbumImage.objects.all().order_by('-uploaded_at')[:6]
    offers = Offer.objects.all().order_by('-created_at')[:6]
    services = Service.objects.all().order_by('-created_at')[:6]
    visas = Visa.objects.all().order_by('-created_at')[:6]  # Add this line
    hotels = Hotel.objects.all().order_by('-created_at')[:6]  # Add this line
    buses = Bus.objects.all().order_by('-created_at')[:6]  # Add this line

    return render(request, "index.html", {
        "destinations": destinations,
        "tickets": tickets,
        "album": album,
        "offers": offers,
        "services": services,
        "visas": visas,  # Add this line
        "hotels": hotels,  # Add this line
        "buses": buses,  # Add this line
    })


# Details Pages
@ratelimit(key='ip', rate='10/m', block=True)
def destination_detail(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    return render(request, "destination_detail.html", {"destination": destination})

@ratelimit(key='ip', rate='10/m', block=True)
def ticket_detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    return render(request, "ticket_detail.html", {"ticket": ticket})

@ratelimit(key='ip', rate='10/m', block=True)
def offer_detail(request, pk):
    offer = get_object_or_404(Offer, pk=pk)
    return render(request, "offer_detail.html", {"offer": offer})

@ratelimit(key='ip', rate='10/m', block=True)
def service_detail(request, pk):
    service = get_object_or_404(Service, pk=pk)
    return render(request, "service_detail.html", {"service": service})

# --- VISA ---
def visa_list(request):
    visas = Visa.objects.all().order_by("-created_at")
    return render(request, "visa_list.html", {"visas": visas})

@ratelimit(key='ip', rate='10/m', block=True)
def visa_detail(request, pk):
    visa = get_object_or_404(Visa, pk=pk)
    return render(request, "visa_detail.html", {"visa": visa})


# --- HOTEL ---
def hotel_list(request):
    hotels = Hotel.objects.all().order_by("-created_at")
    return render(request, "hotel_list.html", {"hotels": hotels})

@ratelimit(key='ip', rate='10/m', block=True)
def hotel_detail(request, pk):
    hotel = get_object_or_404(Hotel, pk=pk)
    return render(request, "hotel_detail.html", {"hotel": hotel})


# --- BUS ---
def bus_list(request):
    buses = Bus.objects.all().order_by("-created_at")
    return render(request, "bus_list.html", {"buses": buses})

@ratelimit(key='ip', rate='10/m', block=True)
def bus_detail(request, pk):
    bus = get_object_or_404(Bus, pk=pk)
    return render(request, "bus_detail.html", {"bus": bus})