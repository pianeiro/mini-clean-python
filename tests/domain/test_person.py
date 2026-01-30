"""
Test suite for the Person domain entity.

This module contains tests that verify the existence and basic
structural properties of the Person entity in isolation from
infrastructure or application layers.
"""

from mini_clean.domain.entities.person import Person

class TestPersonClass:
    """
    Tests for the Person entity instantiation.

    This test suite validates the most fundamental expectations about
    the Person domain entity's instantiation.
    """

    def setup_method(self) -> None:
        self.dummy_height: float = 1.7
        self.dummy_weight: float = 70

    def test_class_exsists(self) -> None:
        """
        Verify that the Person class exists and is importable.

        This test ensures that the System Under Test (SUT) module can be
        imported and that it exposes a Person class, which is a minimum
        requirement for subsequent domain-level behavior tests.
        """
        from types import ModuleType
        from importlib import import_module

        sut_path : str = 'mini_clean.domain.entities.person'

        sut: ModuleType = import_module(sut_path)

        assert hasattr(sut, 'Person')
    
    def test_class_can_be_instantied(self) -> None:
        """
        Verify that the Person class can be instantiated.

        This test ensures that creating an instance of the System Under Test
        (SUT) does not raise errors and results in a non-null object, which
        is a basic requirement for any domain entity.
        """
        sut: Person = Person(self.dummy_height, self.dummy_weight)

        assert sut is not None
    
    def test_class_returns_the_right_type(self) -> None:
        """
        Verify that instantiating the Person class returns an object
        of the expected type.

        This test validates that the SUT instantiation produces an object
        whose runtime type is Person, ensuring type correctness at the
        most fundamental level.
        """
        sut: Person = Person(self.dummy_height, self.dummy_weight)

        assert isinstance(sut, Person)


class TestHeightProperty:
    def setup_method(self) -> None:
        self.dummy_weight: float = 70
        self.dummy_height: float = 1.7

    def test_property_exists(self) -> None:
        cut: Person = Person(self.dummy_height, self.dummy_weight)

        assert cut.height is not None


    def test_property_returns_the_corresponding_parameter(self) -> None:
        height: float = 1.7
        cut: Person = Person(height, self.dummy_weight)

        sut: float = cut.height

        assert sut == height
