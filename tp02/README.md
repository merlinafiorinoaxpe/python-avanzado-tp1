# TP02 - Strength Model

## Summary
Models a basic lifting domain with `Item`, `Hand`, `Person`, and `Person.can_lift`:
- **Item**: An object to be lifted, with `name` and `weight` attributes.
- **Hand**: Represents a hand with a `capacity` attribute and `can_hold(weight: float) -> bool` to check whether it can support a given weight.
- **Person**: Has `total_strength`, `left` (`Hand`), and `right` (`Hand`), and implements `can_lift(item: Item) -> str`.
- **can_lift**: Returns `"one hand"`, `"both hands"`, or `"cannot"`, and raises `ValueError` for negative weights.

## Domain Relationships
- **Composition (`Person` -> `Hand`)**: `Person` is the whole and `Hand` is the part, not inheritance. Removing a `Person` leaves its hands without meaning in this model. Trade-off: modeling injuries, shared hands, or prosthetics would require separating availability/state or revisiting aggregation.
- **Immutability (`Item` with `frozen=True`)**: Prevents accidental mutation of an item's name or weight after creation.

## Run Tests
```bash
python3 -m tp02.main
