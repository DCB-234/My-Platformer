from dataclasses import dataclass
import pygame

class EntityPosition:
    def __init__(
        self, 
        start_pos: pygame.Vector2 = None, 
        start_speed: pygame.Vector2 = None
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

    @property
    def world_pos(self) -> pygame.Vector2:
        return pygame.Vector2(int(self.pos.x // 32), int(self.pos.y // 32))