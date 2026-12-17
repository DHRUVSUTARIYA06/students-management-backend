from fastapi import FastAPI
import psycopg2
app = FastAPI()


#this for demo
# @app.get('/users')
# def get_users():
#     return {'massage' : 'Welcome'}



connection = psycopg2.connect(
    host = 'localhost',
    port = '5432',
    database = 'postgres',
    user = 'postgres',
    password = 'Dhruv@8986'
)


# get all students
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()
 #   print(rows)   [(102, 'Elon', 'React'), (101, 'Steve Jobs', 'AI')]
    result = []
    for row in rows:
        result.append({
            'id' : row[0],
            'name' : row[1],
            'course' : row[2]
        })
    cursor.close()
    return result


#get singel students
@app.get('/students/{id}')
def get_single_student(id : int):
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM  students WHERE id=%s',(id,))
    row = cursor.fetchone()
    return {
        'id' : row[0],
        'name' : row[1],
        'course' : row[2]
    }



