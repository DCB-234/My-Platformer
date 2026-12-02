from game.item.item_stack import ItemStack
from game.item.item_type import ItemType
from game.item.item_registry import ITEM_DEFINITIONS

class Inventory:
    def __init__(self, INVENTORY_SIZE):
        self.INVENTORY_SIZE: int = INVENTORY_SIZE
        self.slots: list = [None for _ in range(self.INVENTORY_SIZE)]

    def add_item(self, item_type: ItemType, slot_index: int=None, amount=1) -> int:

        if amount <= 0:
            return 0

        if slot_index is not None:
            if slot_index >= self.INVENTORY_SIZE or slot_index < 0:
                return amount

            slot = self.slots[slot_index]

            # Empty slot
            if not slot:
                left_over = self.create_new_stack(amount, item_type, slot_index)
                return left_over

            # Add to existing stack
            if slot.item_type == item_type:
                left_over = slot.add_item(amount=amount)
                return left_over

            return amount

        # Find if same item type already exists
        for slot in self.slots:
            if slot is None:
                continue

            if slot.item_type == item_type and not slot.is_full():
                left_over = slot.add_item(amount=amount)

                if self.is_item_addition_available(item_type):
                    return self.add_item(item_type=item_type, amount=left_over)

        # Choose first available empty slot
        for i, slot in enumerate(self.slots):
            if slot is None:
                left_over = self.create_new_stack(amount, item_type, i)

                if self.is_item_addition_available(item_type):
                    return self.add_item(item_type=item_type, amount=left_over)

        return amount

    def transfer_stack(self, slot_index: int, new_slot_index: int, container=None) -> None:
        if container is None:
            container = self

        if container == self and slot_index == new_slot_index:
            return

        if not self.is_in_boundary(slot_index) or not container.is_in_boundary(new_slot_index):
            return

        slot = self.slots[slot_index]
        if slot is None:
            return

        remaining_amount = container.add_item(slot.item_type, new_slot_index, slot.stack_size)
        if remaining_amount == 0:
            self.slots[slot_index] = None
        else:
            slot.stack_size = remaining_amount

    def create_new_stack(self, amount: int, item_type: ItemType, slot_index: int) -> int:
        """Creates an ItemStack object on a slot and returns how much couldn't be added"""

        new_stack_size = min(amount, ITEM_DEFINITIONS[item_type].MAX_STACK_SIZE)
        d_stack_size = amount - new_stack_size

        self.slots[slot_index] = ItemStack(
            stack_size=new_stack_size, item_type=item_type
        )

        return d_stack_size

    def is_in_boundary(self, *indexes) -> bool:
        return all(0<=index<self.INVENTORY_SIZE for index in indexes)

    def is_item_addition_available(self, item_type: ItemType) -> bool:
        for slot in self.slots:
            if slot is None:
                return True

            if slot.item_type == item_type and not slot.is_full():
                return True

        return False