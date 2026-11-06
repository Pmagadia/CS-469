"""Grocery inventory stored in a hash table.

The table is a list of slots. Each item's name gets turned into a slot
number, and every slot holds its own linked list. When two items land in
the same slot, the second one just gets added to the end of that slot's
linked list. That way a collision never kicks anything out.
"""


class HashGroceryStoreInventoryClass:
    """Keeps track of grocery items and their prices in a hash table.

    Attributes:
        table_size (int): how many slots the table has
        table (list): the slots. Each one is None or the first node of a
            linked list.
    """

    class _Node:
        """One item in a slot's linked list.

        Attributes:
            item (str): the item name
            price (str): the item's price
            next (_Node): the next item in the same slot, or None
        """

        def __init__(self, item: str, price: str) -> None:
            """Create a node for one item and its price.

            Args:
                item (str): the item name
                price (str): the price, like "$2.20"
            """
            self.item = item
            self.price = price
            self.next = None

    def __init__(self, tableSize: int) -> None:
        """Set up a table with every slot empty.

        More slots means fewer items share a slot, so the linked lists stay
        short and lookups stay fast. Fewer slots means longer lists.

        Args:
            tableSize (int): how many slots the table should have
        """
        self.table_size = tableSize
        self.table = [None] * tableSize

    def hash_func(self, key: str) -> int:
        """Turn an item name into a number by adding up its characters.

        Each character has an ASCII number, so apple is
        97 + 112 + 112 + 108 + 101 = 530.

        One thing I noticed: any two names with the same letters in a
        different order add up to the same number, so they'll always end
        up in the same slot.

        Args:
            key (str): the item name

        Returns:
            int: the sum of the character values
        """
        total = 0
        for character in key:
            total += ord(character)
        return total

    def insert_item(self, item: str, price: str) -> None:
        """Add an item, or update its price if it's already in the table.

        I only have to look through the one slot the item hashes to,
        not the whole inventory. As long as the slots don't get too
        crowded, that's close to O(1).

        Args:
            item (str): the item name
            price (str): the price, like "$2.20"
        """
        hash_key = self.hash_func(item) % self.table_size

        # Empty slot: this item starts a new linked list there
        if self.table[hash_key] is None:
            self.table[hash_key] = self._Node(item, price)
            return

        # Walk this slot's list, looking for the item
        current = self.table[hash_key]
        while True:
            if current.item == item:
                # Already have it, so just change the price
                current.price = price
                return
            if current.next is None:
                break
            current = current.next

        # Didn't find it, so hook a new node onto the end of the list
        current.next = self._Node(item, price)

    def print_items(self) -> None:
        """Show every slot on its own line, with the items stored there.

        An empty slot prints as [].
        """
        for slot in self.table:
            if slot is None:
                print("[]")
                continue
            print("[", end=" ")
            current = slot
            while current is not None:
                print("(%s, %s) " % (current.item, current.price), end=" ")
                current = current.next
            print("]")

    def find_item(self, key: str):
        """Look up the price of an item.

        Uses the same hash_func as insert_item, so it goes straight to the
        right slot and only checks the items in that one list.

        Args:
            key (str): the item name to look up

        Returns:
            str: the item's price, or None if it isn't in the inventory
        """
        current = self.table[self.hash_func(key) % self.table_size]
        while current is not None:
            if current.item == key:
                return current.price
            current = current.next
        return