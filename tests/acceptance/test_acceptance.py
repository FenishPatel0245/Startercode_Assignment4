"""Business-facing acceptance scenarios using only the application driver."""

import pytest

from drivers.booking_driver import BookingDriver


@pytest.fixture
def driver():
    return BookingDriver()


def test_successful_booking(driver):
    # Given
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)
    # When
    driver.book_tickets(2)
    # Then
    assert driver.booking_succeeded() is True
    assert driver.booking_message() == "Booking successful"
    assert driver.available_seats() == 18


def test_minimum_age_and_exact_capacity(driver):
    # Given
    driver.create_movie("The Batman", 3)
    driver.create_customer("Alex", 13)
    # When
    driver.book_tickets(3)
    # Then
    assert driver.booking_succeeded() is True
    assert driver.booking_message() == "Booking successful"
    assert driver.available_seats() == 0


def test_underage_customer(driver):
    # Given
    driver.create_movie("The Batman", 20)
    driver.create_customer("Tim", 12)
    # When
    driver.book_tickets(1)
    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Customer does not meet age requirement"
    assert driver.available_seats() == 20


@pytest.mark.parametrize("quantity", [0, -2], ids=["zero", "negative"])
def test_invalid_ticket_quantity(driver, quantity):
    # Given
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)
    # When
    driver.book_tickets(quantity)
    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.available_seats() == 20


def test_insufficient_seats(driver):
    # Given
    driver.create_movie("The Batman", 3)
    driver.create_customer("John", 25)
    # When
    driver.book_tickets(4)
    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Not enough seats available"
    assert driver.available_seats() == 3


def test_sold_out_movie(driver):
    # Given
    driver.create_movie("The Batman", 0)
    driver.create_customer("John", 25)
    # When
    driver.book_tickets(1)
    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Movie sold out"
    assert driver.available_seats() == 0


def test_booking_after_last_seat_is_sold(driver):
    # Given
    driver.create_movie("The Batman", 1)
    driver.create_customer("John", 25)
    # When
    driver.book_tickets(1)
    assert driver.booking_succeeded() is True
    assert driver.available_seats() == 0
    driver.book_tickets(1)
    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Movie sold out"
    assert driver.available_seats() == 0
