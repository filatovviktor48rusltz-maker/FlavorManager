from recipe_repository import RecipeRepository
from history_repository import HistoryRepository
from inventory_service import InventoryService

from datetime import datetime


class ProductionService:

    def __init__(self):

        self.recipe_repository = RecipeRepository()

        self.history_repository = HistoryRepository()

        self.inventory = InventoryService()

    # =====================================

    def make_recipe(self, recipe_id, multiplier):

        recipe = self.recipe_repository.get_recipe_items(
            recipe_id
        )

        # Проверяем остатки

        for flavor_id, flavor_name, amount in recipe:

            need = amount * multiplier

            if not self.inventory.can_remove(
                flavor_id,
                need
            ):

                return (
                    False,
                    flavor_name,
                    need
                )

        # Списываем

        for flavor_id, flavor_name, amount in recipe:

            need = amount * multiplier

            self.inventory.remove_flavor(
                flavor_id,
                need
            )

        recipe_info = self.recipe_repository.get_recipe(
            recipe_id
        )

        history_id = self.history_repository.add_history(

            recipe_id,

            recipe_info[1],

            multiplier,

            datetime.now().strftime(
                "%d.%m.%Y %H:%M:%S"
            )
        )

        for flavor_id, flavor_name, amount in recipe:

            self.history_repository.add_item(

                history_id,

                flavor_id,

                flavor_name,

                amount * multiplier
            )

        return (
            True,
            None,
            None
        )