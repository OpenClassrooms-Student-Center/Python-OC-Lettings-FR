"""Views of the lettings app: list and detail of lettings."""

import logging

from django.http import Http404
from django.shortcuts import get_object_or_404, render

from .models import Letting

logger = logging.getLogger(__name__)


def index(request):
    """
    Display the list of all lettings.

    Parameters:
        request (HttpRequest): The HTTP request.

    Returns:
        HttpResponse: The rendered list of lettings.
    """
    lettings_list = Letting.objects.all()
    logger.info("Lettings list displayed: %d letting(s)", len(lettings_list))
    context = {'lettings_list': lettings_list}
    return render(request, 'lettings/index.html', context)


def letting(request, letting_id):
    """
    Display the details of a letting and its address.

    Parameters:
        request (HttpRequest): The HTTP request.
        letting_id (int): Identifier of the letting to display.

    Returns:
        HttpResponse: The rendered letting detail page.

    Raises:
        Http404: If no letting matches letting_id.
    """
    try:
        letting = get_object_or_404(Letting, id=letting_id)
    except Http404:
        logger.warning("Letting not found: id=%s", letting_id)
        raise
    logger.info("Letting displayed: id=%s, title=%r", letting_id, letting.title)
    context = {
        'title': letting.title,
        'address': letting.address,
    }
    return render(request, 'lettings/letting.html', context)
