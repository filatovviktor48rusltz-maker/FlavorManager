from database import Database


class BaseRepository:

    def __init__(self):
        self.db = Database()

    # =====================================

    def get_all(self):
        self.db.cursor.execute("""
            SELECT
                id,
                name,
                weight
            FROM base_ingredients
            ORDER BY name
        """)
        return self.db.cursor.fetchall()

    # =====================================

    def get_all_for_recipe(self):
        self.db.cursor.execute("""
            SELECT
                id,
                name
            FROM base_ingredients
            ORDER BY name
        """)
        return self.db.cursor.fetchall()

    # =====================================

    def get(self, ingredient_id):
        self.db.cursor.execute("""
            SELECT
                id,
                name,
                weight
            FROM base_ingredients
            WHERE id=?
        """, (ingredient_id,))
        return self.db.cursor.fetchone()

    # =====================================

    def get_id_by_name(self, name):
        self.db.cursor.execute("""
            SELECT id
            FROM base_ingredients
            WHERE name=?
        """, (name,))
        row = self.db.cursor.fetchone()
        return row[0] if row else None

    # =====================================

    def add(self, name, weight):
        self.db.cursor.execute("""
            INSERT INTO base_ingredients(
                name,
                weight
            )
            VALUES(?,?)
        """, (name, weight))
        self.db.connection.commit()

    # =====================================

    def update(self, ingredient_id, name, weight):
        self.db.cursor.execute("""
            UPDATE base_ingredients
            SET
                name=?,
                weight=?
            WHERE id=?
        """, (name, weight, ingredient_id))
        self.db.connection.commit()

    # =====================================

    def update_weight(self, ingredient_id, weight):
        self.db.cursor.execute("""
            UPDATE base_ingredients
            SET weight=?
            WHERE id=?
        """, (weight, ingredient_id))
        self.db.connection.commit()

    # =====================================

    def delete(self, ingredient_id):
        self.db.cursor.execute("""
            DELETE FROM base_ingredients
            WHERE id=?
        """, (ingredient_id,))
        self.db.connection.commit()

    # =====================================

    def get_weight(self, ingredient_id):
        self.db.cursor.execute("""
            SELECT weight
            FROM base_ingredients
            WHERE id=?
        """, (ingredient_id,))
        row = self.db.cursor.fetchone()
        return row[0] if row else 0
