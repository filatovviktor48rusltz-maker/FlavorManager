from database import Database


class BaseHistoryRepository:

    def __init__(self):

        self.db = Database()

    # =========================================

    def get_all(self):

        self.db.cursor.execute("""
            SELECT
                id,
                recipe_name,
                multiplier,
                created_at,
                is_undone
            FROM base_history
            ORDER BY id DESC
        """)

        return self.db.cursor.fetchall()

    # =========================================

    def get_items(self, history_id):

        self.db.cursor.execute("""
            SELECT
                ingredient_name,
                amount
            FROM base_history_items
            WHERE history_id=?
        """, (history_id,))

        return self.db.cursor.fetchall()

    # =========================================

    def add_history(
        self,
        recipe_id,
        recipe_name,
        multiplier,
        created_at
    ):

        self.db.cursor.execute("""
            INSERT INTO base_history(
                recipe_id,
                recipe_name,
                multiplier,
                created_at
            )
            VALUES(?,?,?,?)
        """, (
            recipe_id,
            recipe_name,
            multiplier,
            created_at
        ))

        self.db.connection.commit()

        return self.db.cursor.lastrowid

    # =========================================

    def add_item(
        self,
        history_id,
        ingredient_id,
        ingredient_name,
        amount
    ):

        self.db.cursor.execute("""
            INSERT INTO base_history_items(
                history_id,
                ingredient_id,
                ingredient_name,
                amount
            )
            VALUES(?,?,?,?)
        """, (
            history_id,
            ingredient_id,
            ingredient_name,
            amount
        ))

        self.db.connection.commit()

    # =====================================

    def delete_history(self, history_id):

        self.db.cursor.execute("""
            DELETE FROM base_history_items
            WHERE history_id=?
        """, (
            history_id,
        ))

        self.db.cursor.execute("""
            DELETE FROM base_history
            WHERE id=?
        """, (
            history_id,
        ))

        self.db.connection.commit()

    # =====================================

    def is_undone(self, history_id):

        self.db.cursor.execute("""
            SELECT is_undone
            FROM base_history
            WHERE id=?
        """, (history_id,))

        row = self.db.cursor.fetchone()

        return bool(row[0]) if row else False


    # =====================================

    def mark_undone(self, history_id):

        self.db.cursor.execute("""
            UPDATE base_history
            SET is_undone=1
            WHERE id=?
        """, (history_id,))

        self.db.connection.commit()


    # =====================================

    def unmark_undone(self, history_id):

        self.db.cursor.execute("""
            UPDATE base_history
            SET is_undone=0
            WHERE id=?
        """, (history_id,))

        self.db.connection.commit()


    # =====================================

    def get_history_items(self, history_id):

        self.db.cursor.execute("""
            SELECT
                ingredient_id,
                ingredient_name,
                amount
            FROM base_history_items
            WHERE history_id=?
        """, (history_id,))

        return self.db.cursor.fetchall()