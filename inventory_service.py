from flavor_repository import FlavorRepository


class InventoryService:

    def __init__(self):

        self.flavor_repository = FlavorRepository()

    # =====================================

    def add_flavor(self, flavor_id, amount):

        current = self.flavor_repository.get_weight(
            flavor_id
        )

        self.flavor_repository.update_weight(
            flavor_id,
            current + amount
        )

    # =====================================

    def remove_flavor(self, flavor_id, amount):

        current = self.flavor_repository.get_weight(
            flavor_id
        )

        if current < amount:
            return False

        self.flavor_repository.update_weight(
            flavor_id,
            current - amount
        )

        return True
    
    def can_remove(self, flavor_id, amount):

        current = self.flavor_repository.get_weight(
            flavor_id
        )

        return current >= amount