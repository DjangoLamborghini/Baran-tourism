from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from ninja import NinjaAPI
from django.contrib.sitemaps.views import sitemap
from backend.sitemaps import DestinationSitemap # noqa: F401
from django.views.generic import TemplateView
from core.api import api_router
from core.views import (
    home,
    destination_detail,
    ticket_detail,
    offer_detail,
    service_detail,
    visa_list,
    visa_detail,
    hotel_list,
    hotel_detail,
    bus_list,
    bus_detail


)


api = NinjaAPI(title="Tourism API", version="1.0")
api.add_router("/v1/", api_router)  # we'll define this in core/api.py
sitemaps = {
    "destinations": DestinationSitemap,
}

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
    path("", home, name="home"),
    path("destination/<int:pk>/", destination_detail, name="destination_detail"),
    path("ticket/<int:pk>/", ticket_detail, name="ticket_detail"),
    path("offer/<int:pk>/", offer_detail, name="offer_detail"),
    path("service/<int:pk>/", service_detail, name="service_detail"),
    # Visa
    path("visas/", visa_list, name="visa_list"),
    path("visas/<int:pk>/", visa_detail, name="visa_detail"),

    # Hotel
    path("hotels/", hotel_list, name="hotel_list"),
    path("hotels/<int:pk>/", hotel_detail, name="hotel_detail"),

    # Bus
    path("buses/", bus_list, name="bus_list"),
    path("buses/<int:pk>/", bus_detail, name="bus_detail"),

    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"), 
    path("robots.txt", TemplateView.as_view(template_name="robots.txt", content_type="text/plain")),

    path('i18n/', include('django.conf.urls.i18n')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
