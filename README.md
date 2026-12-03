# Movie Ticket Booking System

CSCN73010 Assignment 4 — Fenish Patel. Based on the instructor's starter repository.

## Package and verify

Requires Python 3.9 or later. Run these commands from the repository root:

```bash
python -m venv .venv-build
# Linux/macOS: source .venv-build/bin/activate
# Windows PowerShell: .venv-build\Scripts\Activate.ps1
python -m pip install build pytest
python -m build
python -m pytest -v
deactivate
python -m venv .venv-clean
# Linux/macOS: source .venv-clean/bin/activate
# Windows PowerShell: .venv-clean\Scripts\Activate.ps1
python -m pip install dist/movie_booking_system-1.0.0-py3-none-any.whl
python -m pip show movie-booking-system
movie-booking
python -m movie_booking
```

`dist/` contains the source distribution and wheel. `movie-booking` runs the installed package's demonstration (20 initial seats, 2 booked, 18 remaining). For a separate clean source-distribution installation, create another virtual environment and install `dist/movie_booking_system-1.0.0.tar.gz` instead.

## Acceptance testing

Run `python -m pytest -v tests/acceptance` to execute eight scenarios (two successful, six failure-focused), including underage, zero and negative quantity, insufficient seats, sold-out movie, minimum age, exact capacity and a booking after the last seat is sold. Given/When/Then criteria are documented in `tests/acceptance/acceptance_scenarios.md`. Tests use the `BookingDriver` abstraction rather than creating domain objects directly. Original unit tests remain in `tests/unit/`.

```text
Acceptance tests -> BookingDriver -> BookingSystem -> Movie / Customer
Installed CLI ---------------------> BookingSystem
```
