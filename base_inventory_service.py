from base_repository import BaseRepository


class BaseInventoryService:

    def __init__(self):

        self.repository = BaseRepository()

    # =======================================

    def remove_ingredient(
        self,
        ingredient_id,
        amount
    ):

        current = self.repository.get_weight(
            ingredient_id
        )

        self.repository.update_weight(
            ingredient_id,
            current - amount
        )

    # =======================================

    def add_ingredient(
        self,
        ingredient_id,
        amount
    ):

        current = self.repository.get_weight(
            ingredient_id
        )

        self.repository.update_weight(
            ingredient_id,
            current + amount
        )

    # =======================================

    def get_name(
        self,
        ingredient_id
    ):

        for ingredient in self.repository.get_all():

            if ingredient[0] == ingredient_id:

                return ingredient[1]

        return ""