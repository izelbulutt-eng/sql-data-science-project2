import psycopg2

## Bu değeri localinde çalışırken kendi passwordün yap. Ama kodu pushlarken 'postgres' olarak bırak.
password = 'postgres'


def connect_db():
    conn = psycopg2.connect(
    host="localhost",
    port=5433,
    database="postgres",
    user="postgres",
    password=1234)
    return conn


def question_1_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
   SELECT* FROM data2.students
    where age > 22;
                   ''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_2_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(''' 
    SELECT *
    FROM data2.courses 
    WHERE category ='Veritabanı';
                                   ''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_3_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(''' 
SELECT * 
FROM data2.students
WHERE first_name LIKE 'A%'; 
                   ''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_4_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
SELECT *
FROM data2.courses
WHERE course_name LIKE '%SQL%';
                   ''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_5_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
SELECT *
FROM data2.students 
WHERE age > 22 AND age < 24;            
                   ''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_6_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
SELECT s.first_name , s.last_name 
FROM data2.students AS s
JOIN data2.enrollments AS e
ON s.student_id = e.student_id
                   
''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_7_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
SELECT c.course_name, COUNT(e.student_id) AS student_count
FROM data2.courses AS c
JOIN data2.enrollments AS e
ON c.course_id = e.course_id
WHERE c.course_name LIKE '%SQL%'
GROUP BY c.course_id , c.course_name;

''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_8_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
    SELECT c.course_name , i.name
    FROM data2.courses AS c
    JOIN data2.instructors AS i
    ON c.course_id = i.instructor_id;


''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_9_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
    SELECT s.first_name 
    FROM data2.students AS s 
    LEFT JOIN data2.enrollments AS e 
    ON s.student_id = e.student_id


''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_10_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
    SELECT c.course_name , AVG(s.age) AS average_age
    FROM data2.courses AS c 
    JOIN data2.enrollments AS e 
    ON c.course_id = e.course_id
    JOIN data2.students as s 
    ON e.student_id = s.student_id
    GROUP BY c.course_name;

''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_11_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
SELECT 
    s.first_name,
    s.last_name,
    COUNT(e.course_id) AS total_courses
FROM data2.students AS s
JOIN data2.enrollments AS e
ON s.student_id = e.student_id
GROUP BY s.student_id, s.first_name, s.last_name;
''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_12_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''

SELECT 
    i.name AS instructor_name,
    COUNT(ci.course_id) AS total_courses
FROM instructors AS i
JOIN course_instructors AS ci
    ON i.instructor_id = ci.instructor_id
GROUP BY i.instructor_id, i.name
HAVING COUNT(ci.course_id) > 1;


''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_13_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
SELECT 
    c.course_name,
    COUNT(DISTINCT e.student_id) AS unique_students
FROM courses AS c
JOIN enrollments AS e
    ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name;

''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_14_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
SELECT
    s.first_name,
    s.last_name
FROM students AS  s
JOIN enrollments AS e
    ON s.student_id = e.student_id
JOIN courses AS c
    ON e.course_id = c.course_id
WHERE c.course_name IN ('SQL Temelleri', 'İleri SQL')
GROUP BY s.student_id, s.first_name, s.last_name
HAVING COUNT(DISTINCT c.course_name) = 2;

''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_15_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('''
SELECT
    s.first_name,
    s.last_name,
    c.course_name,
    i.name AS instructor_name,
    e.enrollment_date
FROM students AS  s
JOIN enrollments AS e
    ON s.student_id = e.student_id
JOIN courses AS c
    ON e.course_id = c.course_id
JOIN course_instructors AS ci
    ON c.course_id = ci.course_id
JOIN instructors AS i
    ON ci.instructor_id = i.instructor_id;
''')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data 