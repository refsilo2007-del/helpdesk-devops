import pytest

from helpdesk import build_ticket, calculate_sla, remaining_hours


def test_sla_for_each_priority():
    assert calculate_sla("low") == 72
    assert calculate_sla("medium") == 24
    assert calculate_sla("high") == 8
    assert calculate_sla("critical") == 2


def test_priority_is_normalized():
    assert calculate_sla(" HIGH ") == 8


def test_vip_reduces_sla():
    assert calculate_sla("high", True) == 4


def test_unknown_priority():
    with pytest.raises(ValueError):
        calculate_sla("urgent")


def test_invalid_priority_type():
    with pytest.raises(TypeError):
        calculate_sla(None)


def test_invalid_vip_type():
    with pytest.raises(TypeError):
        calculate_sla("low", "yes")


def test_build_ticket():
    ticket = build_ticket("Printer is unavailable", "critical")
    assert ticket["status"] == "open"
    assert ticket["sla_hours"] == 2


def test_title_is_trimmed():
    ticket = build_ticket("  Network problem  ", "high")
    assert ticket["title"] == "Network problem"


def test_invalid_title_type():
    with pytest.raises(TypeError):
        build_ticket(123, "low")


def test_short_title():
    with pytest.raises(ValueError):
        build_ticket("Err", "low")


def test_long_title():
    with pytest.raises(ValueError):
        build_ticket("x" * 101, "low")


def test_remaining_hours():
    ticket = build_ticket("Database is unavailable", "high")
    assert remaining_hours(ticket, 3) == 5


def test_remaining_hours_never_negative():
    ticket = build_ticket("Database is unavailable", "critical")
    assert remaining_hours(ticket, 10) == 0


def test_negative_elapsed_hours():
    ticket = build_ticket("Database is unavailable", "high")
    with pytest.raises(ValueError):
        remaining_hours(ticket, -1)


@pytest.mark.parametrize("value", [True, "4"])
def test_invalid_elapsed_hours_type(value):
    ticket = build_ticket("Database is unavailable", "high")
    with pytest.raises(TypeError):
        remaining_hours(ticket, value)
def test_build_ticket_min_length():
    ticket = build_ticket("12345", "low")
    assert ticket["title"] == "12345"

def test_build_ticket_status_open():
    ticket = build_ticket("Test", "medium")
    assert ticket["status"] == "open"
def test_title_boundary_min():
    ticket = build_ticket("x" * 5, "low")
    assert len(ticket["title"]) == 5

def test_title_boundary_max():
    ticket = build_ticket("x" * 100, "low")
    assert len(ticket["title"]) == 100
def test_title_too_short():
    with pytest.raises(ValueError):
        build_ticket("Err", "low")

def test_negative_elapsed_hours():
    ticket = build_ticket("DB down", "high")
    with pytest.raises(ValueError):
        remaining_hours(ticket, -5)
def test_invalid_priority_type_none():
    with pytest.raises(TypeError):
        calculate_sla(None)
def test_full_lifecycle():
    ticket = build_ticket("Server error", "critical")
    rem1 = remaining_hours(ticket, 1)
    rem2 = remaining_hours(ticket, ticket["sla_hours"])
    assert rem1 > 0 and rem2 == 0