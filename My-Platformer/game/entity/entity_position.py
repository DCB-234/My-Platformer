from dataclasses import dataclass
import pygame

class EntityPosition:
    def __init__(
        self, 
        start_pos: pygame.Vector2 = None, 
        start_speed: pygame.Vector2 = None,
        center_offset_y: int = None
    ):
        if start_pos is None:
            start_pos = pygame.Vector2(0,0)

        if start_speed is None:
            start_speed = pygame.Vector2(0,0)

        self.prev = start_pos.copy()
        self.pos = start_pos.copy()
        self.interp = start_pos.copy()
        self.speed = start_speed.copy()
        self.direction: int = -1
        self.is_in_air: bool = False

        self.center_offset_y = center_offset_y

    @property
    def world_pos(self) -> pygame.Vector2:
        return pygame.Vector2(int(self.pos.x // 32), int(self.pos.y // 32))

    @property
    def center(self) -> pygame.Vector2:
        return pygame.Vector2(self.pos.x, self.pos.y + self.center_offset_y)