"""
Person domain entity.

This module defines the Person entity, which belongs to the domain
layer of the application according to Clean Architecture principles.

The entity represents a conceptual person within the problem domain.
"""

class Person:
    """
    Domain entity representing a person.

    This class models a person as a core domain concept, holding fundamental
    biometric data used across the system's business rules.

    Parameters
    ----------
    height : float
        The person's height in meters.
    weight : float
        The person's weight in kilograms.

    Attributes
    ----------
    height : float
        The person's height in meters (read-only).
    weight : float
        The person's weight in kilograms (read-only).

    Notes
    -----
    This entity is part of the innermost layer of the architecture and
    must not depend on external frameworks, libraries, or infrastructure
    concerns.
    """     
    def __init__(self, height: float, weight : float) -> None:
        """
        Initialize a Person instance.

        Parameters
        ----------
        height : float
            Height value in meters (must be positive).
        weight : float
            Weight value in kilograms (must be positive).
        """
        self.__height: float = height
        self.__weight: float = weight
    
    @property
    def height(self) -> float:
        """
        float: The current height of the person in meters.
        """
        return self.__height

    @property
    def weight(self) -> float:
        """
        float: The current weight of the person in kilograms.
        """
        return self.__weight
