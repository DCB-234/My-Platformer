from game.block.block import Block
from game.block.block_type import BlockType
import random
import pygame

class Chunk:
    CHUNK_SIZE = 16

    def __init__(self, chunk_pos, world_seed, terrain_generator, cave_generator):
        self.chunk_pos: tuple = chunk_pos
        self.is_modified: bool = False
        self.entities: list = []

        self.blocks: list = [
            [Block(BlockType.AIR) for _ in range(self.CHUNK_SIZE)]
            for _ in range(self.CHUNK_SIZE)
        ]

        self.generate_chunk(world_seed, terrain_generator, cave_generator)

    def generate_chunk(self, world_seed, terrain_generator, cave_generator) -> None:
        chunk_x, chunk_y = self.chunk_pos

        chunk_start_x = chunk_x * self.CHUNK_SIZE
        chunk_start_y = chunk_y * self.CHUNK_SIZE

        height_values = [
            terrain_generator.get_terrain_height(chunk_start_x+local_x)
            for local_x in range(self.CHUNK_SIZE)
        ]

        if chunk_start_y + self.CHUNK_SIZE < min(height_values):
            return

        caves = cave_generator.generate_cave_chunk(chunk_x, chunk_y)

        # Generate chunk based on height map
        for local_x in range(self.CHUNK_SIZE):
            surface_y = height_values[local_x]

            for local_y in range(self.CHUNK_SIZE):
                world_y = chunk_start_y + local_y

                if world_y < surface_y:
                    continue

                if caves[local_y][local_x]:
                    self.blocks[local_y][local_x] = Block(BlockType.AIR)
                    continue

                if world_y == surface_y:
                    self.blocks[local_y][local_x] = Block(BlockType.GRASS)
                elif world_y < surface_y + 3:
                    self.blocks[local_y][local_x] = Block(BlockType.DIRT)
                else:
                    self.blocks[local_y][local_x] = Block(BlockType.STONE)

    def block_tick_random(self, coord, context) -> None:
        block = self.get_block(coord)
        block.tick_random(context)

    def tick(self, world, game_rules) -> None:
        entities_to_transfer = {}

        for i, entity in enumerate(self.entities):
            entity.tick_update(world, game_rules)

            if entity.needs_removal:
                continue

            if self.is_out_of_chunk_bounds(entity.position.world_pos):
                entities_to_transfer[i] = entity

        self.entities = [
            entity for i, entity in enumerate(self.entities) if i not in entities_to_transfer.keys()
            and not entity.needs_removal
        ]

        if entities_to_transfer is None:
            return

        world.chunk_manager.queue_entity_transfer(entities_to_transfer.values())

    def insert_block(self, block_type: BlockType, pos: tuple) -> None:
        ix, iy = pos
        self.blocks[iy][ix] = Block(block_type)
        self.is_modified = True

    def get_block(self, pos: tuple) -> Block:
        ix, iy = pos
        if 0 <= ix < self.CHUNK_SIZE and 0 <= iy < self.CHUNK_SIZE:
            return self.blocks[int(iy)][int(ix)]

    def break_block(self, pos, context) -> None:
        ix, iy = pos
        block = self.blocks[iy][ix]

        if block.block_type == BlockType.AIR:
            return

        block.on_block_break(context)

        self.blocks[iy][ix] = Block(BlockType.AIR)
        self.is_modified = True

    def is_out_of_chunk_bounds(self, world_pos: pygame.Vector2) -> bool:
        return (world_pos.x // self.CHUNK_SIZE, world_pos.y // self.CHUNK_SIZE) != self.chunk_pos

    def get_entities(self) -> list:
        return self.entities

    def interpolate_entities(self, partial_tick: float) -> None:
        for entity in self.entities:
            entity.interpolate(partial_tick)