from .models import SiteSettings
from blog.models import Category


def site_context(request):
    """Makes site settings + nav categories available in every template."""
    return {
        'site_settings': SiteSettings.load(),
        'nav_categories': Category.objects.filter(is_active=True).order_by('name')[:8],
    }
