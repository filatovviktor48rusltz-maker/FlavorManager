import sqlite3
import os


DATABASE_PATH = os.path.join(
    "data",
    "database.db"
)


class Database:

    def __init__(self):

        os.makedirs(
            "data",
            exist_ok=True
        )

        self.connection = sqlite3.connect(
            DATABASE_PATH
        )

        self.cursor = self.connection.cursor()

        self.create_tables()


    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS flavors (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT UNIQUE NOT NULL,

            weight REAL NOT NULL DEFAULT 0

        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS recipes (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT UNIQUE NOT NULL

        )
        """)

        # ---------- Состав рецептов ----------

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS recipe_items (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            recipe_id INTEGER NOT NULL,

            flavor_id INTEGER NOT NULL,

            amount REAL NOT NULL,

            FOREIGN KEY(recipe_id)
                REFERENCES recipes(id)
                ON DELETE CASCADE
            
            FOREIGN KEY(flavor_id)
                REFERENCES flavors(id)

        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            recipe_id INTEGER NOT NULL,

            recipe_name TEXT NOT NULL,

            multiplier INTEGER NOT NULL,

            created_at TEXT NOT NULL,
                            
            is_undone INTEGER DEFAULT 0

        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS history_items (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            history_id INTEGER NOT NULL,

            flavor_id INTEGER NOT NULL,

            flavor_name TEXT NOT NULL,

            amount REAL NOT NULL,

            FOREIGN KEY(history_id)
                REFERENCES history(id)
                ON DELETE CASCADE
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS recipe_tabs(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            position INTEGER DEFAULT 0

        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS recipe_tab_items(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            tab_id INTEGER,

            recipe_id INTEGER,

            position INTEGER DEFAULT 0

        )
        """)

        # ======================================================
        # ИНГРЕДИЕНТЫ ОСНОВЫ
        # ======================================================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS base_ingredients(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL UNIQUE,

            weight REAL NOT NULL
        )
        """)

        # ======================================================
        # РЕЦЕПТЫ ОСНОВЫ
        # ======================================================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS base_recipes(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL
        )
        """)

        # ======================================================
        # СОСТАВ РЕЦЕПТА ОСНОВЫ
        # ======================================================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS base_recipe_items(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            recipe_id INTEGER,

            ingredient_id INTEGER,

            amount REAL,

            FOREIGN KEY(recipe_id) REFERENCES base_recipes(id),

            FOREIGN KEY(ingredient_id) REFERENCES base_ingredients(id)
        )
        """)

        # ======================================================
        # ИСТОРИЯ
        # ======================================================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS base_history(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            recipe_id INTEGER,

            recipe_name TEXT,

            multiplier INTEGER,

            created_at TEXT,

            is_undone INTEGER DEFAULT 0
        )
        """)

        # ======================================================
        # ИСТОРИЯ СОСТАВА
        # ======================================================

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS base_history_items(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            history_id INTEGER,

            ingredient_id INTEGER,

            ingredient_name TEXT,

            amount REAL,

            FOREIGN KEY(history_id) REFERENCES base_history(id)
        )
        """)

        self.connection.commit()


    def close(self):

        self.connection.close()