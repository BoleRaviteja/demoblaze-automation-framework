"""Saves each test result to MySQL. If DB_HOST is not set, it does nothing,
so the tests still run on a machine without MySQL."""
import os

import mysql.connector


def save_result(test_name: str, outcome: str, duration: float) -> None:
    host = os.getenv("DB_HOST")
    if not host:
        return
    try:
        conn = mysql.connector.connect(
            host=host,
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASS", ""),
            database=os.getenv("DB_NAME", "qa_results"),
        )
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO test_results (test_name, outcome, duration) VALUES (%s, %s, %s)",
            (test_name, outcome, duration),
        )
        conn.commit()
        conn.close()
    except mysql.connector.Error as err:
        print(f"[db] could not save result: {err}")
