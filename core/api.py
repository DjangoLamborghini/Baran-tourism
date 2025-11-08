from ninja import Router, Schema
from typing import List, Optional
from .models import Destination, Ticket, AlbumImage
from django.shortcuts import get_object_or_404

api_router = Router()

class DestinationOut(Schema):
    id: int
    title: str
    location: Optional[str]
    description: Optional[str]
    image: Optional[str]
    start_date: Optional[str]
    end_date: Optional[str]

class TicketOut(Schema):
    id: int
    title: str
    location: Optional[str]
    description: Optional[str]
    image: Optional[str]
    start_date: str
    end_date: str
    is_permanent: bool

class AlbumOut(Schema):
    id: int
    title: Optional[str]
    image: str

# Destinations
@api_router.get("/destinations", response=List[DestinationOut])
def list_destinations(request):
    qs = Destination.objects.all().order_by("-created_at")
    return [
        {
            "id": d.id,
            "title": d.title,
            "location": d.location,
            "description": d.description,
            "image": request.build_absolute_uri(d.image.url) if d.image else None,
            "start_date": d.start_date.isoformat() if d.start_date else None,
            "end_date": d.end_date.isoformat() if d.end_date else None,
        } for d in qs
    ]

# Tickets
@api_router.get("/tickets", response=List[TicketOut])
def list_tickets(request):
    qs = Ticket.objects.all().order_by("-created_at")
    return [
        {
            "id": t.id,
            "title": t.title,
            "location": t.location,
            "description": t.description,
            "image": request.build_absolute_uri(t.image.url) if t.image else None,
            "start_date": t.start_date.isoformat(),
            "end_date": t.end_date.isoformat(),
            "is_permanent": t.is_permanent,
        } for t in qs
    ]

# Album
@api_router.get("/album", response=List[AlbumOut])
def list_album(request):
    qs = AlbumImage.objects.all().order_by("-uploaded_at")
    return [
        {
            "id": a.id,
            "title": a.title,
            "image": request.build_absolute_uri(a.image.url),
        } for a in qs
    ]
