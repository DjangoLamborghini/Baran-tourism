from django.contrib.sitemaps import Sitemap
from core.models import Destination

class DestinationSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return Destination.objects.all()

    def lastmod(self, obj):
        return obj.created_at
