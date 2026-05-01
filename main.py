from fastapi import FastAPI
import sqlite3

app = FastAPI()


@app.get("/")
def home():
    return {"message": "University Students API"}


@app.get("/students/gpafrom/{start_gpa}")
def students_gpa_from(start_gpa: float):
    with sqlite3.connect("students.db") as conn:
        cursor = conn.cursor()
        cursor.execute(f"SELECT NAME FROM Students WHERE GPA >= {start_gpa}")
        rows = cursor.fetchall()

    names = []

    for row in rows:
        names.append(row[0])

    return {"number": len(names), "names": names}


@app.get("/students/startyear/{year}")
def students_start_year(year: int):
    with sqlite3.connect("students.db") as conn:
        cursor = conn.cursor()
        cursor.execute(f"SELECT NAME FROM Students WHERE START_YEAR = {year}")
        rows = cursor.fetchall()

    names = []

    for row in rows:
        names.append(row[0])

    return {"start_year": year, "number": len(names), "names": names}


@app.get("/students/yearrange/")
def students_year_range(from_year: int, to_year: int):
    with sqlite3.connect("students.db") as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT NAME FROM Students WHERE START_YEAR >= {from_year} AND START_YEAR <= {to_year}"
        )
        rows = cursor.fetchall()

    names = []

    for row in rows:
        names.append(row[0])

    return {"number": len(names), "names": names}