"""grocery_store_inventory.py

This assignment is to gain knowledge on hash tables using a simple array along with linked list.
A grocery store inventory manager will be implemented for this exercise.
The program stores inventory items in hash tables.
Each storing mechanism is separated into different files, 
such as "simple_array_grocery_store_inventory.py" or "hash_grocery_store_inventory.py,"
where each file contains FileNameClass classes with essential methods for data manipulation.
Note that "grocery_store_inventory.py" with the "main" method has already been provided (download attachment).
As part of the assignment, compare the actual runtime of hash tables operation between two
inventory strucutres and justify in a short paragraph on how it performs. 

"""

from hash_grocery_store_inventory import HashGroceryStoreInventoryClass
from simple_array_grocery_store_inventory import SimpleArrayGroceryStoreInventoryClass
import time

item_list = ["apple", "banana", "milk", "bread", "butter", "cheese", "carrot", "pork", "beef",
                 "mushroom", "fish", "apple", "salt", "pepper", "olive oil", "eggs", "flour"]
item_price = ["$1.10", "$2.20", "$3.30", "$4.40", "$5.50", "$6.60", "$7.70", "$8.80", "$9.90",
                 "$10.10", "$11.11", "$2.20", "$12.12", "$13.13", "$14.14", "$15.15", "$16.16"]

def main():
        print("------ Simple array ------")
        sagsi = SimpleArrayGroceryStoreInventoryClass()
        
        simple_array_insert_start_time = time.perf_counter()
        for i in range(len(item_list)):
                sagsi.insert_item(item_list[i], item_price[i])
        simple_array_insert_end_time = time.perf_counter()
        
        sagsi.print_items()
        
        simple_array_find_start_time = time.perf_counter()
        item = "apple"
        print("price for %s : %s" % (item, sagsi.find_item(item)))
        item = "test"
        print("price for %s : %s" % (item, sagsi.find_item(item)))
        simple_array_find_end_time = time.perf_counter()

        #time summary:
        saInsertOp = simple_array_insert_end_time - simple_array_insert_start_time
        saLookupOp = simple_array_find_end_time - simple_array_find_start_time
        print("-insert: %s\n-lookup: %s\n" %(saInsertOp, saLookupOp))


        print("\n\n------ Hash table ------")
        htgsi = HashGroceryStoreInventoryClass(20)
        hash_table_insert_start_time = time.perf_counter()
        for i in range(len(item_list)):
                htgsi.insert_item(item_list[i], item_price[i])
        hash_table_insert_end_time = time.perf_counter()

        htgsi.print_items()
        
        hash_table_find_start_time = time.perf_counter()
        item = "apple"
        print("price for %s : %s" % (item, htgsi.find_item(item)))
        item = "test"
        print("price for %s : %s" % (item, htgsi.find_item(item)))
        hash_table_find_end_time = time.perf_counter()
        
        #time summary:
        htInsertOp = hash_table_insert_end_time - hash_table_insert_start_time
        htLookupOp = hash_table_find_end_time - hash_table_find_start_time
        print("-insert: %s\n-lookup: %s\n" %(htInsertOp, htLookupOp))

if __name__ == "__main__":
        main()

