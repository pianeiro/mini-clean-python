"""
Test suite for the Person domain entity.

This module contains tests that verify the existence and basic
structural properties of the Person entity in isolation from
infrastructure or application layers.
"""

from types import ModuleType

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

