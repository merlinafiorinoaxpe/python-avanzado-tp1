from dataclasses import dataclass

@dataclass(frozen=True)
class Item:
    name: str
    weight: float
@dataclass(frozen=True)
class Hand:
    capacity: float

    def can_hold(self, weight: float) -> bool:
        return weight <= self.capacity

@dataclass(frozen=True)
class Person:
    name: str
    total_strength: float
    left: Hand
    right: Hand
