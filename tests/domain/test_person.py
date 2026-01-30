"""
Test suite for the Person domain entity.

This module contains tests that verify the existence and basic
structural properties of the Person entity in isolation from
infrastructure or application layers.
"""

from types import ModuleType

from mini_clean.domain.entities.person import Person

class TestPerson:
    """
    Tests for the Person entity.

    This test suite validates the most fundamental expectations about
    the Person domain entity, starting with its existence and basic
    instantiation semantics.
    """

    def test_person_class_exsists(self) -> None:
        """
        Verify that the Person class exists and is importable.

        This test ensures that the System Under Test (SUT) module can be
        imported and that it exposes a Person class, which is a minimum
        requirement for subsequent domain-level behavior tests.
        """
        
        from importlib import import_module

        sut_path : str = 'mini_clean.domain.entities.person'

        sut: ModuleType = import_module(sut_path)

        assert hasattr(sut, 'Person')
    
    def test_person_class_can_be_instantied(self) -> None:
        """
        Verify that the Person class can be instantiated.

        This test ensures that creating an instance of the System Under Test
        (SUT) does not raise errors and results in a non-null object, which
        is a basic requirement for any domain entity.
        """
        dummy_height = 1.7
        dummy_weight = 70

        sut: Person = Person(dummy_height, dummy_weight)

        assert sut is not None
    
    def test_person_class_returns_the_right_type(self) -> None:
        """
        Verify that instantiating the Person class returns an object
        of the expected type.

        This test validates that the SUT instantiation produces an object
        whose runtime type is Person, ensuring type correctness at the
        most fundamental level.
        """
        dummy_height = 1.7
        dummy_weight = 70

        sut: Person = Person(dummy_height, dummy_weight)

        assert isinstance(sut, Person)


class TestHeightProperty:

    def test_the_property_exists(self) -> None:
        dummy_weight: float = 70
        dummy_height: float = 1.7
        cut: Person = Person(dummy_height, dummy_weight)

        assert cut.height is not None


    def test_the_property_returns_the_corresponding_parameter(self) -> None:
        dummy_weight: float = 70
        height: float = 1.7
        cut: Person = Person(height, dummy_weight)

        sut: float = cut.height

        assert sut == height
