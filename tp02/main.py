from .strength import Item, Hand, Person

if __name__ == "__main__":
    merlina = Person("Merlina", 85.0, Hand(20.0), Hand(22.0))
    fausto = Person("Fausto", 90.0, Hand(27.0), Hand(25.0))

    pen = Item("pen", 0.5)
    stackable_chair = Item("stackable chair", 2.0)
    bulgarian_bag = Item("bulgarian bag", 38.0)
    wardrobe = Item("wardrobe", 120.0)
    long_wood_table = Item("long table", 70.0)

    assert merlina.can_lift(pen) == "one hand"
    assert merlina.can_lift(stackable_chair) == "one hand"
    assert fausto.can_lift(bulgarian_bag) == "both hands"
    assert fausto.can_lift(wardrobe) == "cannot"
    assert fausto.can_lift(long_wood_table) == "cannot"

    try:
        merlina.can_lift(Item("error", -1.0))
        assert False, "Expected ValueError"
    except ValueError:
        pass

    print("OK")
