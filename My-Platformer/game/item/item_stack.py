from game.item.item_type import ItemType
from game.item.item_registry import ITEM_DEFINITIONS
import pygame

class ItemStack:
    def __init__(self, stack_size, item_type):
        self.stack_size: int = stack_size
        self.item_type: ItemType = item_type

    def get_item(self):
        return ITEM_DEFINITIONS[self.item_type]

    def on_item_right_click(self, world, entity_player, mouse_world: pygame.Vector2) -> None:
        self.get_item().on_item_right_click(self, world, entity_player, mouse_world)

    def add_item(self, amount: int=1) -> int:
        """Returns how much couldn't be added to the item_stack"""

        if self.is_full():
            return amount

        if amount <= 0:
            return 0

        max_stack_size = self.get_item().MAX_STACK_SIZE
        new_stack_size = min(self.stack_size + amount, max_stack_size)

        d_stack_size = new_stack_size - self.stack_size
        left_over = amount - d_stack_size

        self.stack_size = new_stack_size
        return left_over

    def remove_item(self, amount: int=1) -> int:
        """Returns how much couldn't be removed from the item_stack"""

        if amount <= 0:
            return 0

        new_stack_size = max(self.stack_size - amount, 0)

        d_stack_size = self.stack_size - new_stack_size
        left_over = amount - d_stack_size

        self.stack_size = new_stack_size
        return left_over

    def is_full(self) -> bool:
        return self.stack_size >= self.get_item().MAX_STACK_SIZE