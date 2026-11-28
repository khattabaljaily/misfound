from django.conf import settings
from django.utils.translation import get_language


def company(request):
    """The company that owns and operates Misfound, for the footer and the legal pages."""
    arabic = (get_language() or 'ar').startswith('ar')
    return {
        # name and address in the language the visitor is reading
        'COMPANY_DISPLAY_NAME': settings.COMPANY_NAME_AR if arabic else settings.COMPANY_NAME,
        'COMPANY_DISPLAY_ADDRESS': settings.COMPANY_ADDRESS_AR if arabic else settings.COMPANY_ADDRESS_EN,
        'COMPANY_NAME': settings.COMPANY_NAME,
        'COMPANY_NAME_AR': settings.COMPANY_NAME_AR,
        'COMPANY_CR_NUMBER': settings.COMPANY_CR_NUMBER,
        'COMPANY_URL': settings.COMPANY_URL,
        'COMPANY_SUPPORT_EMAIL': settings.COMPANY_SUPPORT_EMAIL,
        'COMPANY_ADDRESS_EN': settings.COMPANY_ADDRESS_EN,
        'COMPANY_ADDRESS_AR': settings.COMPANY_ADDRESS_AR,
    }
