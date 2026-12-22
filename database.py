import os

import mysql.connector
from mysql.connector import Error

from dotenv import load_dotenv

load_dotenv()


def get_connection():

    try:

        connection = mysql.connector.connect(

            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")

        )

        return connection

    except Error as e:

        print("Database connection error:", e)

        return None


def save_history(instruction, tool, result):

    connection = get_connection()

    if connection:

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
            INSERT INTO agent_history
            (user_instruction, tool_used, result)
            VALUES (%s, %s, %s)
            """

            cursor.execute(
                query,
                (instruction, tool, str(result))
            )

            connection.commit()

        finally:

            if cursor:
                cursor.close()

            connection.close()


def get_history():

    connection = get_connection()

    if connection:

        cursor = None

        try:

            cursor = connection.cursor(
                dictionary=True
            )

            cursor.execute(
                """
                SELECT *
                FROM agent_history
                ORDER BY id DESC
                LIMIT 10
                """
            )

            return cursor.fetchall()

        finally:

            if cursor:
                cursor.close()

            connection.close()

    return []