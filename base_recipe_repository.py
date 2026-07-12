from database import Database


class BaseRecipeRepository:

    def __init__(self):
        self.db = Database()

    # ==============================

    def get_all(self):
        self.db.cursor.execute("""
            SELECT id, name
            FROM base_recipes
            ORDER BY name
        """)
        return self.db.cursor.fetchall()

    # ==============================

    def get_recipe(self, recipe_id):
        self.db.cursor.execute("""
            SELECT id, name
            FROM base_recipes
            WHERE id=?
        """, (recipe_id,))
        return self.db.cursor.fetchone()

    # ==============================

    def add_recipe(self, name):
        self.db.cursor.execute("""
            INSERT INTO base_recipes(name)
            VALUES(?)
        """, (name,))
        self.db.connection.commit()
        return self.db.cursor.lastrowid

    # ==============================

    def update_recipe(self, recipe_id, name):
        self.db.cursor.execute("""
            UPDATE base_recipes
            SET name=?
            WHERE id=?
        """, (name, recipe_id))
        self.db.connection.commit()

    # ==============================

    def delete_recipe(self, recipe_id):
        self.delete_recipe_items(recipe_id)
        self.db.cursor.execute("""
            DELETE FROM base_recipes
            WHERE id=?
        """, (recipe_id,))
        self.db.connection.commit()

    # ==============================

    def add_item(self, recipe_id, ingredient_id, amount):
        self.db.cursor.execute("""
            INSERT INTO base_recipe_items(
                recipe_id,
                ingredient_id,
                amount
            )
            VALUES(?,?,?)
        """, (recipe_id, ingredient_id, amount))
        self.db.connection.commit()

    # ==============================

    def delete_recipe_items(self, recipe_id):
        self.db.cursor.execute("""
            DELETE FROM base_recipe_items
            WHERE recipe_id=?
        """, (recipe_id,))
        self.db.connection.commit()

    # ==============================

    def get_recipe_items(self, recipe_id):
        self.db.cursor.execute("""
            SELECT
                base_ingredients.id,
                base_ingredients.name,
                base_recipe_items.amount
            FROM base_recipe_items
            JOIN base_ingredients
              ON base_recipe_items.ingredient_id = base_ingredients.id
            WHERE base_recipe_items.recipe_id=?
            ORDER BY base_ingredients.name
        """, (recipe_id,))
        return self.db.cursor.fetchall()
