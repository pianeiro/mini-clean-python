"""
Test suite for the Person domain entity.

This module contains unit tests that verify the structural integrity,
instantiation, and internal state of the Person entity, ensuring that
fundamental business rules are respected in isolation.
"""

from mini_clean.domain.entities.person import Person

class TestPersonClass:
    """
    Tests for the Person entity instantiation.

    Validates the minimum expectations regarding the class's existence 
    and its ability to be correctly instantiated within the domain.
    """

    def setup_method(self) -> None:
        self.dummy_height: float = 1.7
        self.dummy_weight: float = 70

    def test_class_exists(self) -> None:
        """
        Verify that the Person class exists and is importable.

        Ensures that the SUT (System Under Test) is accessible at the 
        specified domain path, a prerequisite for any business logic.
        """
        from types import ModuleType
        from importlib import import_module

        sut_path: str = 'mini_clean.domain.entities.person'
        sut: ModuleType = import_module(sut_path)

        assert hasattr(sut, 'Person')
    
    def test_class_can_be_instantiated(self) -> None:
        """
        Verify that the Person class can be successfully instantiated.

        Ensures that the entity constructor accepts mandatory parameters 
        without raising unexpected exceptions.
        """
        sut: Person = Person(self.dummy_height, self.dummy_weight)

        assert sut is not None
    
    def test_class_returns_the_right_type(self) -> None:
        """
        Verify that the returned instance is of type Person.

        Validates runtime type consistency to ensure the object factory 
        does not return unwanted subtypes or null types.
        """
        sut: Person = Person(self.dummy_height, self.dummy_weight)

        assert isinstance(sut, Person)


class TestHeightProperty:
    """
    Contract tests for the 'height' property.

    Ensures that the height attribute is correctly exposed and maintains 
    the consistency of the data provided during construction.
    """

    def setup_method(self) -> None:
        self.dummy_weight: float = 70
        self.dummy_height: float = 1.7

    def test_property_exists(self) -> None:
        """
        Verify that the 'height' attribute is accessible in the instance.
        """
        cut: Person = Person(self.dummy_height, self.dummy_weight)

        assert hasattr(cut, 'height')

    def test_property_returns_the_corresponding_parameter(self) -> None:
        """
        Verify that the value returned by the property matches the input.

        This test validates the direct mapping between the domain input 
        and the entity's internal state.
        """
        height: float = 1.85
        cut: Person = Person(height, self.dummy_weight)

        sut: float = cut.height

        assert sut == height

class TestWeightProperty:
    """
    Contract tests for the 'weight' property.

    Ensures that the weight attribute is correctly exposed and reflects 
    the domain state accurately.
    """

    def setup_method(self) -> None:
        self.dummy_height: float = 1.7
        self.dummy_weight: float = 70.0

    def test_property_exists(self) -> None:
        """
        Verify that the 'weight' attribute is accessible in the instance.
        """
        cut: Person = Person(self.dummy_height, self.dummy_weight)

        assert hasattr(cut, 'weight')


    def test_property_returns_the_corresponding_parameter(self) -> None:
        """
        Verify that the weight value matches the one provided at instantiation.
        """
        weight: float = 85.5
        cut: Person = Person(self.dummy_height, weight)

        sut: float = cut.weight

        assert sut == weight