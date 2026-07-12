from database import Database


class RecipeRepository:

    def __init__(self):

        self.db = Database()

    # ---------------------------------

    def add_recipe(self, name):

        self.db.cursor.execute(
            """
            INSERT INTO recipes(name)
            VALUES(?)
            """,
            (name,)
        )

        self.db.connection.commit()

        return self.db.cursor.lastrowid

    # ---------------------------------

    def add_item(self, recipe_id, flavor_id, amount):

        self.db.cursor.execute(
            """
            INSERT INTO recipe_items(
                recipe_id,
                flavor_id,
                amount
            )

            VALUES(?,?,?)
            """,
            (
                recipe_id,
                flavor_id,
                amount
            )
        )

        self.db.connection.commit()

    def get_all(self):

        self.db.cursor.execute("""
            SELECT id, name
            FROM recipes
            ORDER BY name
        """)

        return self.db.cursor.fetchall()
    
    def get_recipe_items(self, recipe_id):

        self.db.cursor.execute("""
            SELECT
                flavors.id,
                flavors.name,
                recipe_items.amount
            FROM recipe_items

            JOIN flavors
                ON flavors.id = recipe_items.flavor_id

            WHERE recipe_items.recipe_id = ?
        """, (recipe_id,))

        return self.db.cursor.fetchall()
    
    def get_recipe(self, recipe_id):

        self.db.cursor.execute("""
            SELECT id, name
            FROM recipes
            WHERE id = ?
        """, (recipe_id,))

        return self.db.cursor.fetchone()
    
    def update_recipe(self, recipe_id, name):

        self.db.cursor.execute("""
            UPDATE recipes
            SET name = ?
            WHERE id = ?
        """, (
            name,
            recipe_id
        ))

        self.db.connection.commit()

    def delete_recipe_items(self, recipe_id):

        self.db.cursor.execute("""
            DELETE FROM recipe_items
            WHERE recipe_id = ?
        """, (recipe_id,))

        self.db.connection.commit()

    def delete_recipe(self, recipe_id):

        self.delete_recipe_items(recipe_id)

        self.db.cursor.execute("""
            DELETE FROM recipes
            WHERE id = ?
        """, (recipe_id,))

        self.db.connection.commit()