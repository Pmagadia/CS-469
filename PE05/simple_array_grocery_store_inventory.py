"""Grocery inventory stored in two plain Python lists.

One list holds the item names and the other holds the prices. They stay
lined up by index, so the price for items[3] is always prices[3]. Same
idea as the names and phone numbers back in PE01.
"""


class SimpleArrayGroceryStoreInventoryClass:
    """Keeps track of grocery items and their prices with two lists.

    Attributes:
        items (list): item names, newest one first
        prices (list): prices, at the same index as their item
    """

    def __init__(self) -> None:
        """Set up empty lists for the items and their prices."""
        self.items = []
        self.prices = []

    def insert_item(self, item: str, price: str) -> None:
        """Add an item, or update its price if it's already in the inventory.

        To find out if the item is already there, I have to check the list
        one item at a time, which is O(n). A new item goes in at the front,
        and that's O(n) too since everything behind it has to shift over.

        Args:
            item (str): the item name
            price (str): the price, like "$2.20"
        """
        for index in range(len(self.items)):
            if self.items[index] == item:
                # Already have it, so just change the price
                self.prices[index] = price
                return

        # New item: put it at the front of both lists so they stay in sync
        self.items.insert(0, item)
        self.prices.insert(0, price)

    def print_items(self) -> None:
        """Show every item with its price, like [ (apple, $2.20) ... ]."""
        print("[", end=" ")
        for index in range(len(self.items)):
            print("(%s, %s) " % (self.items[index], self.prices[index]), end=" ")
        print("]")

    def find_item(self, item: str):
        """Look up the price of an item.

        This has to check the items one by one until it finds a match,
        so it's O(n), same as simple search.

        Args:
            item (str): the item name to look up

        Returns:
            str: the item's price, or None if it isn't in the inventory
        """
        for index in range(len(self.items)):
            if self.items[index] == item:
                return self.prices[index]
        return