"""Tests of the lettings views."""

import logging

import pytest
from django.urls import reverse
from pytest_django.asserts import assertContains, assertTemplateUsed


def test_index_view_lists_lettings(client, letting):
    """
    Check that the index page displays the existing lettings.

    Parameters:
        client (Client): Django test client provided by pytest-django.
        letting (Letting): The letting fixture.
    """
    response = client.get(reverse('lettings:index'))
    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/index.html')
    assertContains(response, 'Cozy Beach House')


@pytest.mark.django_db
def test_index_view_without_lettings(client):
    """
    Check that the index page is displayed even when there is no letting.

    Parameters:
        client (Client): Django test client provided by pytest-django.
    """
    response = client.get(reverse('lettings:index'))
    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/index.html')


def test_letting_view(client, letting):
    """
    Check that the detail page displays the letting and its address.

    Parameters:
        client (Client): Django test client provided by pytest-django.
        letting (Letting): The letting fixture.
    """
    response = client.get(reverse('lettings:letting', kwargs={'letting_id': letting.id}))
    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/letting.html')
    assertContains(response, 'Cozy Beach House')
    assertContains(response, '42 Main Street')
    assertContains(response, 'Springfield')


@pytest.mark.django_db
def test_unknown_letting_returns_404(client):
    """
    Check that requesting a letting that does not exist returns the custom 404 page.

    Parameters:
        client (Client): Django test client provided by pytest-django.
    """
    response = client.get(reverse('lettings:letting', kwargs={'letting_id': 999}))
    assert response.status_code == 404
    assertTemplateUsed(response, '404.html')


def test_letting_view_logs_info(client, letting, caplog):
    """
    Check that displaying a letting writes an INFO log with its id and title.

    Parameters:
        client (Client): Django test client provided by pytest-django.
        letting (Letting): The letting fixture.
        caplog (LogCaptureFixture): pytest fixture capturing the emitted logs.
    """
    with caplog.at_level(logging.INFO, logger='lettings.views'):
        client.get(reverse('lettings:letting', kwargs={'letting_id': letting.id}))
    expected = f"Letting displayed: id={letting.id}, title='Cozy Beach House'"
    assert ('lettings.views', logging.INFO, expected) in caplog.record_tuples


@pytest.mark.django_db
def test_unknown_letting_logs_warning(client, caplog):
    """
    Check that requesting an unknown letting writes a WARNING log with the requested id.

    Parameters:
        client (Client): Django test client provided by pytest-django.
        caplog (LogCaptureFixture): pytest fixture capturing the emitted logs.
    """
    with caplog.at_level(logging.WARNING, logger='lettings.views'):
        client.get(reverse('lettings:letting', kwargs={'letting_id': 999}))
    assert ('lettings.views', logging.WARNING,
            'Letting not found: id=999') in caplog.record_tuples
