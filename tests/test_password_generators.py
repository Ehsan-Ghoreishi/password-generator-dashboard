import string

import pytest

from password_generators import (
    MemorablePasswordGenerator,
    PinGenerator,
    RandomPasswordGenerator,
)


def test_pin_is_digits_of_requested_length():
    pin = PinGenerator(8).generate()
    assert len(pin) == 8 and pin.isdigit()


def test_random_password_respects_options():
    plain = RandomPasswordGenerator(200).generate()
    assert set(plain) <= set(string.ascii_letters)
    full = RandomPasswordGenerator(500, True, True)
    assert set(full.characters) == set(
        string.ascii_letters + string.digits + string.punctuation
    )


def test_memorable_with_custom_vocabulary():
    # regression: self.vocabulary was never set when a vocabulary was passed
    gen = MemorablePasswordGenerator(3, separator="-", vocabulary=["alpha", "beta"])
    words = gen.generate().split("-")
    assert len(words) == 3 and set(words) <= {"alpha", "beta"}


def test_memorable_capitalize():
    gen = MemorablePasswordGenerator(4, capitalize=True, vocabulary=["alpha"])
    assert gen.generate() == "Alpha_Alpha_Alpha_Alpha"


@pytest.mark.parametrize(
    "factory",
    [
        lambda: PinGenerator(0),
        lambda: RandomPasswordGenerator(0),
        lambda: MemorablePasswordGenerator(0, vocabulary=["a"]),
        lambda: MemorablePasswordGenerator(2, vocabulary=[]),
    ],
)
def test_invalid_arguments_raise(factory):
    with pytest.raises(ValueError):
        factory()
