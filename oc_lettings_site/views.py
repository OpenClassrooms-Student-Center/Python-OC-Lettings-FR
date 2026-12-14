"""Views of the oc_lettings_site package: home page."""

import logging

from django.shortcuts import render

logger = logging.getLogger(__name__)


def index(request):
    """
    Display the home page of the website.

    Parameters:
        request (HttpRequest): The HTTP request.

    Returns:
        HttpResponse: The rendered home page.
    """
    logger.info("Home page displayed")
    return render(request, 'index.html')
