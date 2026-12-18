from fastapi import FastAPI,HTTPException
import psycopg2
from pydantic import BaseModel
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


class Students(BaseModel):
    id : int = None
    name : str = None
    course : str = None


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
    try:
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM  students WHERE id=%s',(id,))
        row = cursor.fetchone()
        cursor.close()
        return {
            'id' : row[0],
            'name' : row[1],
            'course' : row[2]
        }
    except:
        raise HTTPException(status_code = 404,detail='ID Not Found')

# create Studetn Record

@app.post('/students')
def create_students_record(student : Students):
    try:
        # print(student.id,student.name,student.course)
        cursor = connection.cursor()
        cursor.execute('INSERT INTO students VALUES (%s,%s,%s)',(student.id,student.name,student.course))
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=201,detail='Studetn Record Sucseesfully Created')
    except psycopg2.IntegrityError:
        connection.rollback()
        cursor.close()
        raise HTTPException(status_code=400,detail='ID Alredy Exist')

# Update THe studetns Record

@app.put('/students/{id}')
def update_student_record(id : int,student : Students):
    try:
        cursor = connection.cursor()
        cursor.execute('UPDATE students SET id=%s,name=%s,course=%s WHERE id=%s',(student.id,student.name,student.course,id))
        if(cursor.rowcount == 0):
            cursor.close()
            raise HTTPException(status_code=404,detail='ID Does Not Exist')
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=200,detail='Record Updated successfully')
    except psycopg2.IntegrityError:
            connection.rollback()
            cursor.close()
            raise HTTPException(status_code=400,detail='ID Alredy Exist')

# Partial update
@app.patch('/students/{id}')
def updare_student_name(id : int,student : Students):
    try:
        cursor = connection.cursor()
        if(student.id != None):
                    cursor.execute('UPDATE students SET id=%s WHERE id=%s',(student.id,id))
        if(student.name != None):
            cursor.execute('UPDATE students SET name=%s WHERE id=%s',(student.name,id))
        if(student.course != None):
                    cursor.execute('UPDATE students SET course=%s WHERE id=%s',(student.course,id))
        if(cursor.rowcount == 0):
            cursor.close()
            raise HTTPException(status_code=404,detail='ID Does Not Exist')
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=200,detail='Record Updated successfully') 
    except psycopg2.IntegrityError:
                connection.rollback()
                cursor.close()
                raise HTTPException(status_code=400,detail='ID Alredy Exist')
        

# DElete Studetn record 
@app.delete('/students/{id}')
def delete_student_record(id: int):
    cursor = connection.cursor()
    try:
        cursor.execute('DELETE FROM students WHERE id=%s', (id,))
        if cursor.rowcount == 0:
            connection.rollback()
            raise HTTPException(status_code=404, detail='ID Does Not Exist')
        connection.commit()
        return {'detail': 'Student record deleted successfully'}
    finally:
        cursor.close()
