from dataclasses import dataclass

@dataclass(frozen=True)
class Item:
    name: str
    weight: float
@dataclass(frozen=True)
class Hand:
    capacity: float

    def can_hold(self, weigth: float) -> bool:
        return weigth <= self.capacity

@dataclass()
class Person:
    name: str
    total_strength: float
    left: Hand
    right: Hand

    def can_lift(self, item: Item) -> str:
        if item.weight < 0:
                    raise ValueError("Weigth must be non-negative.")
        if item.weight > self.total_strength:
            return "cannot"
        if self.left.can_hold(item.weight) or self.right.can_hold(item.weight):
            return "one hand"
        if item.weight <= self.left.capacity + self.right.capacity:
            return "both hands"
        return "cannot"
        
            

