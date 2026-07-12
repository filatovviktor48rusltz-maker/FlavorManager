from database import Database


class RecipeTabsRepository:

    def __init__(self):

        self.db = Database()

    # ======================================

    def get_all_tabs(self):

        self.db.cursor.execute("""
            SELECT id, name
            FROM recipe_tabs
            ORDER BY position, id
        """)

        return self.db.cursor.fetchall()

    # ======================================

    def add_tab(self, name):

        self.db.cursor.execute("""
            INSERT INTO recipe_tabs(name)
            VALUES(?)
        """, (name,))

        self.db.connection.commit()

        return self.db.cursor.lastrowid

    # ======================================

    def delete_tab(self, tab_id):

        self.db.cursor.execute("""
            DELETE FROM recipe_tab_items
            WHERE tab_id=?
        """, (tab_id,))

        self.db.cursor.execute("""
            DELETE FROM recipe_tabs
            WHERE id=?
        """, (tab_id,))

        self.db.connection.commit()

    # ======================================

    def add_recipe_to_tab(self, tab_id, recipe_id):

        self.db.cursor.execute("""
            INSERT INTO recipe_tab_items(
                tab_id,
                recipe_id
            )
            VALUES(?,?)
        """, (
            tab_id,
            recipe_id
        ))

        self.db.connection.commit()

    # ======================================

    def get_tab_recipes(self, tab_id):

        self.db.cursor.execute("""
            SELECT recipe_id
            FROM recipe_tab_items
            WHERE tab_id=?
            ORDER BY position,id
        """, (tab_id,))

        return [
            row[0]
            for row in self.db.cursor.fetchall()
        ]
    
    def get_recipes(self, tab_id):

        self.db.cursor.execute("""
            SELECT
                recipes.id,
                recipes.name
            FROM recipe_tab_items

            JOIN recipes
                ON recipes.id = recipe_tab_items.recipe_id

            WHERE recipe_tab_items.tab_id = ?

            ORDER BY recipe_tab_items.position,
                    recipe_tab_items.id
        """, (tab_id,))

        return self.db.cursor.fetchall()

    def remove_recipe_from_tab(self, tab_id, recipe_id):

        self.db.cursor.execute("""
            DELETE FROM recipe_tab_items
            WHERE tab_id = ?
            AND recipe_id = ?
        """, (
            tab_id,
            recipe_id
        ))

        self.db.connection.commit()

    def rename_tab(self, tab_id, new_name):

        self.db.cursor.execute("""
            UPDATE recipe_tabs
            SET name = ?
            WHERE id = ?
        """, (
            new_name,
            tab_id
        ))

        self.db.connection.commit()

    def delete_tab(self, tab_id):

        self.db.cursor.execute("""
            DELETE FROM recipe_tab_items
            WHERE tab_id=?
        """, (tab_id,))

        self.db.cursor.execute("""
            DELETE FROM recipe_tabs
            WHERE id=?
        """, (tab_id,))

        self.db.connection.commit()