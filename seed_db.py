from faker import Faker
import sqlite3
import random
from datetime import datetime, timedelta
from main import DB_NAME, create_table

fake = Faker('uk_UA')
Faker.seed(42)
def random_datetime_str(days_back=50):
    now = datetime.now()
    delta = timedelta(
                    days=random.randint(0,days_back),
                    hours=random.randint(0, 23),
                    minutes=random.randint(0, 59),
                    seconds=random.randint(0, 59))
    dt = now -delta
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def insert_many_and_get_ids(conn ,sql,rows):
    ids = []
    cur = conn.cursor()
    for row in rows:
        cur.execute(sql,row)
        ids.append(cur.lastrowid)

    conn.commit()
    return ids
def seed_groups(conn):
    groups_name =["ФК-11", "ФК-12", "КН-21", "КН-22"]
    rows = [(name,) for name in groups_name]

    sql = "INSERT INTO groups(name) VALUES (?);"
    groups_ids = insert_many_and_get_ids(conn ,sql,rows)
    print("Створено груп:",len(groups_ids),"IDs",groups_ids)
    return groups_ids
def seed_grades(conn,student_ids,subject_ids):
    rows = []
    for student_id in student_ids:
        subjects_for_student = random.sample(subject_ids , k=min(len(subject_ids),random.randint(3,5)))
        for subj_id  in subjects_for_student:
            n_grades = random.randint(2,4)
            for _ in range(n_grades):
                grade = random.randint(1,12)
                rows.append((subj_id,student_id,grade))
    sql = "INSERT INTO grades(subjects_id, students_id, grades) VALUES(?,?,?);"
    grade_ids = insert_many_and_get_ids(conn, sql, rows)
    print("Створено оцінок", len(grade_ids))
    return grade_ids

def seed_teachers(conn):
    teacher_name =[fake.name()for _ in range(4)]
    rows = [(name,) for name in teacher_name]

    sql = "INSERT INTO teachers(name) VALUES (?);"
    teacher_ids = insert_many_and_get_ids(conn ,sql,rows)
    print("Створено викладачів:",len(teacher_ids),"IDs",teacher_ids)
    return teacher_ids

def seed_subjects(conn,teacher_ids):
    subject_names  =[
        "Математика", "Фізика", "Інформатика", "Історія",
        "Українська мова", "Англійська", "Біологія", "Геометрія"
    ]

    subject_pick = list(subject_names)
    
    rows=[]

    for name in subject_pick:
        teacher_id =random.choice(teacher_ids)
        rows.append((name,teacher_id))
    
    sql = "INSERT INTO subjects(name_subjects,teacher_id) VALUES (?, ?);"
    subject_ids = insert_many_and_get_ids(conn, sql, rows)
    print("Створено предметів:", len(subject_ids), "IDs:", subject_ids)
    return subject_ids
    
def seed_students(conn, group_ids , n_students=None):
    if n_students is None:
        n_students = random.randint(30,50)
    
    rows =[]
    for _ in range(n_students):
        name = fake.name()
        group_id = random.choice(group_ids)
        rows.append((name,group_id))

    sql = "INSERT INTO students (name, group_id) VALUES (?, ?);"
    student_ids = insert_many_and_get_ids(conn, sql, rows)
    print("Створено студентів:", len(student_ids), "IDs приклад:", student_ids[:5], "...")
    return student_ids
def seed_magazine(conn,student_ids,subject_ids):
    rows = []
    for student_id in student_ids:
        subjects_for_student = random.sample(subject_ids , k=min(len(subject_ids),random.randint(3,5)))
        n_records = random.randint(10,25)
        for _ in range(n_records):
            subj_id= random.choice(subjects_for_student)
            assessment  = random.randint(1,12)
            dt_str = random_datetime_str(90)
            rows.append((assessment, subj_id, student_id, dt_str))
    sql ="""
        INSERT INTO magazine(assessments, subjects_id, students_id, data_assessments)
        VALUES (?, ?, ?, ?);

    """
    magazine_ids = insert_many_and_get_ids(conn, sql, rows)
    print("Створено записів у magazine:", len(magazine_ids))
    return magazine_ids
def main():
   
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    create_table()
    group_ids = seed_groups(conn)
    teacher_ids = seed_teachers(conn)
    subject_ids = seed_subjects(conn, teacher_ids)
    student_ids =seed_students(conn , group_ids)

    seed_grades(conn, student_ids, subject_ids)
    seed_magazine(conn, student_ids, subject_ids)
    conn.close()

if __name__ =='__main__':
    main()