from database import Database


class FlavorRepository:


    def __init__(self):

        self.db = Database()


    def get_all(self):

        self.db.cursor.execute(
            """
            SELECT id, name, weight
            FROM flavors
            ORDER BY name
            """
        )

        return self.db.cursor.fetchall()



    def add(self, name, weight):

        self.db.cursor.execute(
            """
            INSERT INTO flavors(name, weight)
            VALUES (?, ?)
            """,
            (
                name,
                weight
            )
        )

        self.db.connection.commit()



    def update(self, id_, name, weight):

        self.db.cursor.execute(
            """
            UPDATE flavors

            SET name=?,
                weight=?

            WHERE id=?
            """,
            (
                name,
                weight,
                id_
            )
        )

        self.db.connection.commit()



    def delete(self, id_):

        self.db.cursor.execute(
            """
            DELETE FROM flavors
            WHERE id=?
            """,
            (id_,)
        )

        self.db.connection.commit()
     # ---------------------------------

    def get_names(self):

        self.db.cursor.execute("""
            SELECT name
            FROM flavors
            ORDER BY name
        """)

        return [row[0] for row in self.db.cursor.fetchall()]
    
        # ---------------------------------

    def get_all(self):

        self.db.cursor.execute("""
            SELECT id, name, weight
            FROM flavors
            ORDER BY name
        """)

        return self.db.cursor.fetchall()
    
    def get_all_for_recipe(self):

        self.db.cursor.execute("""
            SELECT id, name
            FROM flavors
            ORDER BY name
        """)

        return self.db.cursor.fetchall()
    
        # ---------------------------------

    def get_id_by_name(self, name):

        self.db.cursor.execute("""
            SELECT id
            FROM flavors
            WHERE name = ?
        """, (name,))

        row = self.db.cursor.fetchone()

        if row:
            return row[0]

        return None
    
    def get_weight(self, flavor_id):

        self.db.cursor.execute("""
            SELECT weight
            FROM flavors
            WHERE id = ?
        """, (flavor_id,))

        row = self.db.cursor.fetchone()

        if row:
            return row[0]

        return 0
    
    def update_weight(self, flavor_id, new_weight):

        self.db.cursor.execute("""
            UPDATE flavors
            SET weight = ?
            WHERE id = ?
        """, (
            new_weight,
            flavor_id
        ))

        self.db.connection.commit()