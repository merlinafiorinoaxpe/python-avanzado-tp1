To add a new source, create a `Source` subclass that implements `play()` without modifying `Player` or `change_source()`.
This satisfies the **O** in SOLID (Open/Closed): the system stays open to extension and closed to modification.
With 20 sources, an `if` chain becomes a fragile, hard-to-read block that is prone to bugs whenever a case is added or removed.
Polymorphism avoids that coupled growth.
