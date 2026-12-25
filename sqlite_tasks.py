import sqlite3 as sql  
import os              
import pandas as pd    
import numpy as np     
import sys             
pd.set_option('display.width',1000)     
base_directory=os.path.dirname(os.path.abspath(__file__))      
DB_file=os.path.join(base_directory,"employess.db")       
xl_file=os.path.join(base_directory,"employess.xlsx")
for i in[DB_file,xl_file]:     
 if os.path.exists(i):
  os.remove(i)
conn=sql.connect(DB_file)   
cursor=conn.cursor()
cursor.execute("PRAGMA foreign_keys=ON;") 


    #                                             QUES 1

cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees(
    emp_id INTEGER PRIMARY KEY AUTOINCREMENT,
    emp_name TEXT NOT NULL,
    department TEXT,
    salary REAL CHECK(salary>15000),
    hire_date   TEXT
    );
""")
conn.commit()
print("successfull")

emp_details=[("jaee","engg",20000,"2025/09/15"),
             ("ashmi","sales",21000,"2026/09/16"),
             ("tanuja","sales",30000,"2026/04/01"),
             ("bhumika","marketing",18000,"2026/04/26"),         
             ("anushka","engg",52000,"2026/09/19")]

emp_sql="""
INSERT INTO employees(emp_name,department,salary,hire_date)VALUES(?,?,?,?);
"""
cursor.executemany(emp_sql,emp_details)
conn.commit()
print("yes")


#READ ENG SALARY MORE THEN 50000
cursor.execute("""
SELECT emp_id,emp_name,department,hire_date
FROM employees 
WHERE department=? AND salary>? ;
""",("engg",50000))
info = cursor.fetchall()
for i in info:
    print(i)
conn.commit()



# Update]:** Grant an 8% appraisal bump (`salary = salary * 1.08`) to all employees belonging to the `Sales` department.
#salary=salary*1.08 to dep=sales 
cursor.execute("""
UPDATE employees 
SET salary=salary*1.08
WHERE department=?;
""",("sales",))

conn.commit()
print("update done")
print(pd.read_sql_query("SELECT emp_id,emp_name,department,salary,hire_date FROM employees",conn).to_string(index=False))


#  [Delete]:** Delete employee records who were hired before a specific year and verify the count of remaining active employees.


cursor.execute("""
DELETE FROM employees
WHERE  hire_date<?;
""",("2026/01/01",))
conn.commit()
print("delete done")

print(pd.read_sql_query("SELECT emp_id,emp_name,department,salary,hire_date FROM employees",conn).to_string(index=False))

cursor.execute("SELECT COUNT(*) FROM employees")
count=cursor.fetchone()[0]

print("Remaining employees:",count)

                                        # QUES 2

cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(
    product_id INTEGER PRIMARY KEY,
    sku_code TEXT UNIQUE,
    product_name TEXT,
    stock_quantity INTEGER CHECK(stock_quantity>=0),
    unit_price REAL
    );
""")
conn.commit()
print("succesfull")

product_details=[(1,"AB12","computer",5,55000),
                 (2,"CD34","laptop",54,35000),
                 (3,"EF56","mobile",60,25000),
                 (4,"GH78","keyboard",12,1000),
                 (5,"JK94","mouse",10,50),
                 (6,"LM45","ipad",0,56000)]
pro_sql="""

INSERT INTO products(product_id,sku_code,product_name,stock_quantity,unit_price)VALUES(?,?,?,?,?)
"""
cursor.executemany(pro_sql,product_details)
conn.commit()
print("details done")


# [Read]:** Retrieve all products where `stock_quantity` is below 10 (low stock alert) and `unit_price` exceeds $100.
cursor.execute("""
SELECT product_name
FROM products 
WHERE stock_quantity <? AND unit_price > ?;
""",(10,100))
result=cursor.fetchall()
for i in result:
    print(i)

# update price by 5% 

cursor.execute("""
UPDATE products
SET unit_price=unit_price*1.05
WHERE stock_quantity>?;
""",(50,))
conn.commit()
print("update done")

print(pd.read_sql_query("SELECT product_id,sku_code,product_name,stock_quantity,unit_price FROM products",conn).to_string(index=False))


#DELETE 0 STOCK CHECK NEGATIVE STOCK

cursor.execute("""
DELETE FROM products
WHERE stock_quantity = ?
""",(0,))

conn.commit()
print("delete successfull")
print(pd.read_sql_query("SELECT * FROM products",conn).to_string(index=False))

cursor.execute("""
SELECT * FROM products
WHERE stock_quantity<?;
""",(0,))

abc=cursor.fetchall()
if len(abc)==0:
 print("no active negative stocks")
else:
 print("negative stocks found") 

                                                            #    ques 3 
# customer banking and account registry

cursor.execute("""
    CREATE TABLE IF NOT EXISTS accounts(
    acc_no INTEGER PRIMARY KEY,
    holder_name TEXT,
    account_type TEXT CHECK(account_type IN('savings','checking')),
    balance REAL CHECK(balance >= 0),
    status TEXT DEFAULT 'Active'
    );
""")

acc_details=[(123,"jaee","savings",20000),
             (456,"ashmi","checking",500),
             (789,"tanuja","checking",2400),
             (458,"bhumika","savings",700),
             (673,"anushka","savings",0)]

acc_sql="""
INSERT INTO accounts(acc_no,holder_name,account_type,balance)VALUES(?,?,?,?)
"""

cursor.executemany(acc_sql,acc_details)
conn.commit()
print("details done")

# sum and avg (incomplete)

# [Update]:** Deduct a monthly maintenance fee of $25 from all 'Checking' accounts having a balance greater than $1,000.
cursor.execute("""
UPDATE accounts
SET balance = balance-25
WHERE account_type = ? AND balance > ?;
""",("checking",1000))

conn.commit()
print("update done ")

print(pd.read_sql_query("SELECT acc_no,holder_name,account_type,balance,status FROM accounts",conn).to_string(index=False))

# [Delete]:** Delete or deactivate accounts marked with a balance equal to 0, ensuring no foreign reference errors occur

cursor.execute("""
DELETE FROM accounts 
WHERE balance = ?;
""",(0,))
conn.commit()
print("delete done")

print(pd.read_sql_query("SELECT acc_no,holder_name, account_type,balance ,status FROM accounts",conn).to_string(index=False))


#     
#                                     QUES 4   



cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors(
doc_id INTEGER PRIMARY KEY NOT NULL,
name TEXT ,
specialization TEXT
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS admissions(
admission_id INTEGER PRIMARY KEY NOT NULL,
patient_name TEXT,
doc_id INTERGER NOT NULL,
admission_date TEXT,
discharge_date TEXT,
FOREIGN KEY (doc_id) REFERENCES doctors(doc_id) ON DELETE CASCADE
);

""")

conn.commit()
print("successfull")



#create table details 

doctor_details=[(101,"Dr.pranav","cardiology"),
                (102,"Dr. amit","neurology"),
                (103,"Dr. Riya" , "Orthopedics"),
                (7,"priya","101","2026/12/20",None)]

doc_sql="""
INSERT INTO doctors(doc_id,name,specialization)VALUES(?,?,?)

"""
cursor.executemany(doc_sql,doctor_details)
conn.commit()
print("doc table done")

admission_details=[(1,"raj","101","2026/08/12","2026/08/19"),
                   (2,"rohit","103","2026/08/11","2026/08/20"),
                   (3,"tanvi","103","2026/09/23","2026/09/30"),
                   (4,"tina","101","2026/09/01","2026/09/10"),
                   (5,"sahil","102","2026/07/10","2026/07/14"),
                   (6,"rahul","102","2026/06/21","2026/06/27")]

admission_sql="""
INSERT INTO admissions(admission_id,patient_name,doc_id,admission_date,discharge_date)VALUES(?,?,?,?,?)
"""

cursor.executemany(admission_sql,admission_details)
conn.commit()
print("addmission table done ")


# [Read]:** Perform an `INNER JOIN` between `admissions` and `doctors` to list all currently admitted patients (where `discharge_date IS NULL`).

cursor.execute("""
SELECT
    admissions.patient_name,
    doctors.name,
    doctors.specialization,
    admissions.admission_date
FROM admissions
INNER JOIN doctors
ON admissions.doc_id = doctors.doc_id
WHERE admissions.discharge_date IS NULL;
""")

result = cursor.fetchall()

for i in result:
    print(i)

                                                    #    ques 5 

cursor.execute("""
    CREATE TABLE IF NOT EXISTS enrollement(
    enrollement_id INTEGER PRIMARY KEY,
    student_id INTEGER UNIQUE,
    course_code TEXT UNIQUE,
    semester TEXT UNIQUE,
    grade_points REAL 

    )   
""")

conn.commit()
print("successfull")

enrollement_details=[(101,1,"ENG","first",3.5),
                     (102,2,"math","second",3.0),
                     (103,3,"hin","third",3.6),
                     (104,4,"marathi","fourth",4.5),
                     (105,5,"geo","fifth",3.1),
                     (106,6,"sans","sixth",4.6),
                     (107,7,"hist","seventh",None),
                     (108,8,"sci","eigth",0)]

enrol_sql="""
INSERT INTO enrollement(enrollement_id,student_id,course_code,semester,grade_points)VALUES(?,?,?,?,?)
"""

cursor.executemany(enrol_sql,enrollement_details)
conn.commit()
print("table details done ")



q1="""
SELECT 
AVG(grade_points) AS grade_pt_avg
FROM enrollement
"""
print(pd.read_sql_query(q1,conn).to_string(index=False))

# UPDATE BY 0.5

cursor.execute("""
UPDATE enrollement
SET grade_points=grade_points + 0.5 
WHERE course_code= ?

""" , ("ENG",))
conn.commit()

print(pd.read_sql_query("SELECT * FROM enrollement",conn).to_string(index=False))


cursor.execute("""
DELETE FROM enrollement
WHERE grade_points = 0
OR grade_points IS NULL;
""")

conn.commit()

print(pd.read_sql_query(
    "SELECT * FROM enrollement",conn
).to_string(index=False))
                                        # QUES 6 

cursor.execute("""
    CREATE TABLE IF NOT EXISTS warehouse(
    bin_id TEXT PRIMARY KEY ,
    item_name TEXT,
    warehouse_zone TEXT,
    recoder_level INTEGER ,
    quantity_on_hand INTEGER
    )


""")

conn.commit()
print("successfull")

warehouse_details=[("B001","laptop","A",20,15),
                   ("B002","mobile","B",50,35),
                   ("B003","keyboard","C",40,30),
                   ("B004","printer","A",60,66),
                   ("B005","table","C",45,34),
                   ("B006","mouse","A",30,22)]

warehouse_sql="""
INSERT INTO warehouse(bin_id,item_name,warehouse_zone,recoder_level,quantity_on_hand)VALUES(?,?,?,?,?)
"""
cursor.executemany(warehouse_sql,warehouse_details)
conn.commit()

print("details done ")


q1="""
SELECT * FROM warehouse
WHERE warehouse_zone="A" AND quantity_on_hand <= recoder_level

"""
conn.commit()
print(pd.read_sql_query(q1,conn).to_string(index=False))



cursor.execute("""
UPDATE warehouse 
SET quantity_on_hand=quantity_on_hand+50
WHERE warehouse_zone="B"

""")

conn.commit()
print("after adding 50 in quantity on hand of zone B : ")
print(pd.read_sql_query("SELECT * FROM warehouse",conn).to_string(index=False))

#DELETE 

cursor.execute("""
DELETE FROM warehouse
WHERE bin_id = "B006"
""")
conn.commit()
print(pd.read_sql_query("SELECT * FROM warehouse",conn).to_string(index=False))

                                        #    QUES 7

cursor.execute("""
    CREATE TABLE IF NOT EXISTS trips (
    trip_id INTEGER PRIMARY KEY,
    driver_id INTEGER,
    rider_id INTEGER,
    distance REAL,
    fare_amount REAL,
    trip_status TEXT,
    time TEXT

    );

""")
conn.commit()
print("successfull")

trip_details=[(1,101,21,180,1000,"completed","18:00"),
              (2,102,22,250,1200,"in_progress","02:00"),
              (3,101,23,0,2000,"cancelled","05:00"),
              (4,103,24,300,3200,"in_progress","07:00"),
              (5,102,25,100,500,"completed","01:00"),
              (6,103,26,500,5400,"in_progress","06:00"),
              (7,101,27,350,2200,"cancelled","22:00")]

trip_sql="""
INSERT INTO trips(trip_id,driver_id,rider_id,distance,fare_amount,trip_status,time)VALUES(?,?,?,?,?,?,?)
"""

cursor.executemany(trip_sql,trip_details)

conn.commit()
print("trips table done ")

#total revenue , avg trip distance 
q1="""
SELECT driver_id ,
SUM(fare_amount) AS total_revenue,
AVG(distance) AS average_trip_distance
FROM trips
WHERE trip_status = "completed"
GROUP BY driver_id
"""

print(pd.read_sql_query(q1,conn).to_string(index=False))

cursor.execute("""
UPDATE trips 
SET fare_amount=fare_amount*1.15
WHERE time >="05:00" AND time<= "18:00";

""")
conn.commit()
print(pd.read_sql_query("SELECT * FROM trips",conn).to_string(index=False))


cursor.execute("""
DELETE FROM trips 
WHERE trip_status  = "cancelled" AND distance = 0;

""")
conn.commit()
print(pd.read_sql_query("SELECT * FROM trips",conn).to_string(index=False))



                                                                    # QUES 8 

cursor.execute("""
    CREATE TABLE IF NOT EXISTS rooms(
    room_no INTEGER PRIMARY KEY,
    room_type TEXT CHECK(room_type IN ('single','double','suite')),
    nightly_rates REAL,
    is_clean INTEGER CHECK(is_clean IN (0,1))

    );

""")

conn.commit()
print("successfull")


room_details=[(101,"single",200,1),
              (102,"double",100,0),
              (103,"single",3000,0),
              (104,"suite",200,1),
              (105,"suite",1200,0),
              (106,"single",200,1),
              (107,"double",2100,1),
              (108,"single",2200,0)]

room_sql="""
INSERT INTO rooms(room_no,room_type,nightly_rates,is_clean)VALUES(?,?,?,?);

"""
cursor.executemany(room_sql,room_details)
conn.commit()

print("details done")
#read
q1="""

SELECT * FROM rooms
WHERE room_type = "suite" AND nightly_rates <= 250 AND is_clean = 1;

"""
print(pd.read_sql_query(q1,conn).to_string(index=False))

#update 

cursor.execute("""
UPDATE rooms 
SET is_clean = 1
WHERE is_clean = 0
""")
print(pd.read_sql_query("SELECT * FROM rooms",conn).to_string(index=False))


 

                                                    #    QUES 9 

cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
isbn TEXT PRIMARY KEY ,
title TEXT,
author TEXT,
total_copies INTEGER,
available_copies INTEGER CHECK(available_copies<=total_copies)
);
""")

conn.commit()
print("successfull")

book_details=[("BN12","book1","a",10,5),
              ("BN23","book2","b",20,0),
              ("BN34","book3","c",12,10),
              ("BN56","book4","d",20,10),
              ("BN67","book5","e",10,0)]

book_sql="""
INSERT INTO books(isbn,title,author,total_copies,available_copies)VALUES(?,?,?,?,?);

"""
cursor.executemany(book_sql,book_details)
conn.commit()
print("books details done ")

cursor.execute("""
SELECT title FROM books 
WHERE available_copies = 0 
ORDER BY author ASC

""")
result = cursor.fetchall()

for row in result:
    print(row)


#update 
cursor.execute("""
UPDATE books 
SET available_copies=available_copies-1
WHERE isbn=?;

""",("BN12",))
print(pd.read_sql_query("SELECT* FROM books",conn).to_string(index=False))

#delete
cursor.execute("""
DELETE FROM books
WHERE isbn = ?;

""",("BN56",))
print(pd.read_sql_query("SELECT * FROM books",conn).to_string(index=False))

                                    #  QUES 10 

cursor.execute("""
    CREATE TABLE IF NOT EXISTS subscription(
    sub_id INTEGER PRIMARY KEY , 
    user_email TEXT  UNIQUE ,
    tier TEXT,
    monthly_cost REAL,
    auto_renew BOOLEAN,
    start_date TEXT,
    validity_date TEXT
    );

""")
conn.commit()
print("successfull")

sub_details=[(101,"jaeenaik@gmail.com","primimum",2500,True,"2025/01/01","2025/12/01"),
             (102,"abc@gmail.com","primimum",1000,False,"2026/02/12","2026/08/30"),
             (103,"ashmi12@gmail.com","free",500,False,"2026/05/01","2026/12/02"),
             (104,"tanu23@gmail.com","standard",3100,True,"2025/02/15","2025/04/15"),
             (105,"xyz56@gmail.com","free",2100,False,"2025/08/02","2025/11/01"),
             (106,"fgh@gmail.com","free",1700,True,"2025/11/10","2025/12/30")]

sub_sql="""
INSERT INTO subscription(sub_id,user_email,tier,monthly_cost,auto_renew,start_date,validity_date)VALUES(?,?,?,?,?,?,?);

"""
cursor.executemany(sub_sql,sub_details)
conn.commit()
print("details done ")


#read

#update
cursor.execute("""
UPDATE subscription 
SET tier = "premimum" , monthly_cost=monthly_cost+100
WHERE tier="standard"
""")
print(pd.read_sql_query("SELECT * FROM subscription",conn).to_string(index=False))

#delete                   

cursor.execute("""
DELETE FROM subscription
WHERE auto_renew = 0
AND validity_date < date('now');
""")

conn.commit()

print(pd.read_sql_query(
    "SELECT * FROM subscription",conn
).to_string(index=False))

                                            #  QUES 11


cursor.execute("""
    CREATE TABLE IF NOT EXISTS food_orders(
    order_id INTEGER PRIMARY KEY,
    table_no INTEGER,
    item_name TEXT,
    price REAL,
    order_status TEXT

    );
""")

conn.commit()
print("sucessfull")

order_details=[(101,1,"pizza",1000,"served"),
               (102,2,"biryani",400,"served"),
               (103,3,"pav bhaji",250,"cancelled"),
               (104,4,"misal pav",300,"served"),
               (105,3,"sandwhich",250,"served"),
               (106,1,"noodles",100,"cancelled")]

order_sql="""
INSERT INTO food_orders(order_id,table_no,item_name,price,order_status)VALUES(?,?,?,?,?);
"""

cursor.executemany(order_sql,order_details)
conn.commit()
print("details done")

q1="""

SELECT table_no,
    SUM(price) AS total_bill
FROM food_orders
WHERE order_status = "served"
GROUP BY table_no


"""
print(pd.read_sql_query(q1,conn).to_string(index=False))

#update 

cursor.execute("""
UPDATE food_orders
SET order_status = "Billed"
WHERE table_no = 2

""")
print(pd.read_sql_query("SELECT * FROM food_orders",conn).to_string(index=False))
conn.commit()
#DELETE 
cursor.execute("""
DELETE FROM food_orders
WHERE order_status = "cancelled"
""")
print(pd.read_sql_query("SELECT * FROM food_orders",conn).to_string(index=False))
conn.commit()

                        # QEU 12

cursor.execute("""
CREATE TABLE IF NOT EXISTS members(
member_id INTEGER PRIMARY KEY,
name TEXT,
membership_plan TEXT,
visits_count INTEGER DEFAULT 0,
is_active INTEGER
);
""")

conn.commit()
print("sucessfull")

mem_details=[(101,"jaee","gold",20,1),
             (102,"ashmi","silver",30,0),
             (103,"tanuja","gold",1,0),
             (104,"bhumika","platinum",35,1),
             (105,"anushka","silver",11,1)]

mem_sql="""
INSERT INTO members(member_id,name,membership_plan,visits_count,is_active)VALUES(?,?,?,?,?);

"""
cursor.executemany(mem_sql,mem_details)
print("details done")

q1="""
SELECT * FROM members 
WHERE is_active = 1 AND visits_count >= 20;

"""
print(pd.read_sql_query(q1,conn).to_string(index=False))

#UPDATE 
cursor.execute("""
UPDATE members
SET visits_count=visits_count+1
WHERE member_id = 101

""")
print(pd.read_sql_query("SELECT * FROM members",conn).to_string(index=False))

#DELETE 

cursor.execute("""
DELETE FROM members
WHERE is_active = 0;

""")
print(pd.read_sql_query("SELECT * FROM members",conn).to_string(index=False))

                             #    QUE 13

cursor.execute("""
    CREATE TABLE IF NOT EXISTS property_listing(
    property_id INTEGER PRIMARY KEY,
    address TEXT,
    city TEXT,
    sq_feet INTEGER,
    asking_price REAL,
    status TEXT,
    l_date TEXT
    );

""")

conn.commit()
print("Sucessfull")

pro_details=[(101,"nashik road","nashik",1800,440000,"available","2026/07/01"),
             (102,"mg road","pune",1700,210000,"available","2026/06/01"),
             (103,"shahu nagar","nashik",1700,390000,"sold","2026/05/02"),
             (104,"FC road","pune",1900,280000,"sold","2026/02/05"),
             (105,"gandhi nagar","pune",1000,100000,"available","2026/07/01")]

pro_sql="""
INSERT INTO property_listing(property_id,address,city,sq_feet,asking_price,status,l_date)VALUES(?,?,?,?,?,?,?);
"""
cursor.executemany(pro_sql,pro_details)

print("details done")

q1="""
SELECT *
FROM property_listing
WHERE city = "pune"
AND sq_feet >= 1500
AND asking_price < 500000;
"""

print(pd.read_sql_query(q1,conn).to_string(index=False))

#UPDATE               DOUBT

cursor.execute("""
UPDATE property_listing
SET asking_price=asking_price-0.95
WHERE l_date < date('now','-60 days')

""")
print(pd.read_sql_query("SELECT * FROM property_listing",conn).to_string(index=False))

# DELETE 

cursor.execute("""
DELETE FROM property_listing
WHERE status = "sold"
""")
print(pd.read_sql_query("SELECT * FROM property_listing",conn).to_string(index=False))

                                    #   QUES 14

cursor.execute("""
CREATE TABLE IF NOT EXISTS flights(
flight_no TEXT PRIMARY KEY,
origin TEXT,
destination TEXT,
total_seats INTEGER,
status TEXT,
booked_seats INTEGER CHECK(booked_seats<=total_seats)
);

""")
conn.commit()
print("successfull")

flights_details=[("A101","ord","jfk",50,"active",40),
                 ("A102","dfg","gyt",60,"active",12),
                 ("A103","ord","jfk",30,"grounded",29),
                 ("A104","fgh","vcx",60,"grounded",55),
                 ("A105","ord","jfk",50,"active",34)]

f_sql="""
INSERT INTO flights(flight_no , origin,destinition,total_seats,status,booked_seats)VALUES(?,?,?,?,?,?);
"""

cursor.executemany(f_sql,flights_details)
conn.commit()
print("details done")  

# read 

q1="""
SELECT flight_no FROM flights
WHERE origin = "ord" AND destinition = "jfk" AND booked_seats>=10 

"""
conn.commit()
print(pd.read_sql_query(q1,conn).to_string(index=False))

cursor.execute("""
SELECT flight_no,
        origin,
        destinition,
        (total_seats - booked_seats) AS available_seats
FROM flights
WHERE origin = "ord"
AND destinition = "jfk"
AND available_seats >= 10


""")
result=cursor.fetchall()
for i in result:
 print(i)

#update
cursor.execute("""
UPDATE flights 
SET booked_seats=booked_seats+2
WHERE flight_no = "A101"
""")
print(pd.read_sql_query("SELECT * FROM flights",conn).to_string(index=False))
conn.commit()
#DELETE

cursor.execute("""
DELETE FROM flights
WHERE status = "grounded"

""")
print(pd.read_sql_query("SELECT * FROM flights",conn).to_string(index=False))
conn.commit()


                                                #    QUES 15

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses(
course_id INTEGER PRIMARY KEY ,
title TEXT,
instructor TEXT,
price REAL,
ratings CHECK(ratings BETWEEN 1.0 AND 5.0),
stud_registered INTEGER

);

""")

course_details=[(101,"python","rahul",4000,4.5,6),
                (102,"cpp","rahul",3000,2.0,4),
                (103,"java","neha",4500,4.6,7),
                (104,"ML","riya",5000,2.4,1),
                (105,"analytics","rohan",2000,4.7,10)]

c_sql="""
INSERT INTO courses(course_id,title,instructor,price,ratings,stud_registered)VALUES(?,?,?,?,?,?);

"""

cursor.executemany(c_sql,course_details)
conn.commit()
print("details done")

cursor.execute("""
SELECT * FROM courses 
WHERE ratings>=4.5 ORDER BY price  DESC

""")

result=cursor.fetchall()
for i in result:
 print(i)

conn.commit()

#update 
cursor.execute("""
UPDATE courses 
SET price = price-20
WHERE instructor = "rahul"

""")
print(pd.read_sql_query("SELECT* FROM courses",conn).to_string(index=False))

conn.commit()
#delete
cursor.execute("""
DELETE FROM courses 
WHERE ratings<2.5 AND stud_registered<5;
""")
print(pd.read_sql_query("SELECT * FROM courses",conn).to_string(index=False))
conn.commit()


                                            # QUES 16


cursor.execute("""
CREATE TABLE IF NOT EXISTS repair_jobs(
job_id INTEGER PRIMARY KEY ,
license_plate TEXT ,
service_type TEXT,
labor_cost REAL,
is_complete INTEGER ,
repair_date TEXT,
outstanding_balance INTEGER
);

""")
conn.commit()
print("successfull")

job_details=[(1,"a101","oil change",2000,1,"2026/03/04",200),
             (2,"a102","brake_pad_replacement",120,0,"2023/03/03",0),
             (3,"a103","engine tuning",1000,1,"2026/09/12",0),
             (4,"a104","oil change",150,0,"2023/02/12",0),
             (5,"a105","brake_pad_replacement",200,0,"2026/03/23",100),
             (6,"a106","oil change " ,300,1,"2026/09/25",0)]


job_sql="""
INSERT INTO repair_jobs(job_id,license_plate,service_type,labor_cost,is_complete,repair_date,outstanding_balance)VALUES(?,?,?,?,?,?,?);
"""
cursor.executemany(job_sql,job_details)
conn.commit()
print("details done ")

cursor.execute("""
SELECT * FROM repair_jobs 
WHERE is_complete = 0 AND labor_cost>=200;

""")
result=cursor.fetchall()
for i in result:
 print(i)


cursor.execute("""
UPDATE repair_jobs
SET is_complete = 1 , labor_cost = labor_cost+50
WHERE job_id = 4 

""")
conn.commit()
print(pd.read_sql_query("SELECT * FROM repair_jobs",conn).to_string(index=False))


cursor.execute("""
DELETE FROM repair_jobs
WHERE repair_date < date('now' , '-2 years') AND outstanding_balance = 0


""")
print(pd.read_sql_query("SELECT * FROM repair_jobs",conn).to_string(index=False))

                                    #   QUES 17


cursor.execute("""
CREATE TABLE IF NOT EXISTS tickets(
ticket_id INTEGER PRIMARY KEY ,
requester_email TEXT,
priority TEXT CHECK(priority IN ('LOW','MEDIUM','HIGH','CRITICAL')),
status TEXT,
date TEXT,
time TEXT
);


""")
conn.commit()
print("successfull")

ticket_details=[(1,"abc1@gmail.com","LOW","opened","2026/02/01","10:00"),
                (2,"dfg2@gmail.com","CRITICAL","opened","2026/05/12","9:00"),
                (3,"hgf21@gmail.com","MEDIUM","spam","2026/10/12","12:00"),
                (4,"dfg33@gmail.com","HIGH","opened","2026/10/11","11:00"),
                (5,"rkh234@gmail.com","HIGH","duplicate","2026/11/07","10:00"),
                (6,"sed25@gmail.com","LOW","opened","2026/10/21","11:00")]

tickect_sql="""
INSERT INTO tickets(ticket_id,requester_email,priority,status,date,time)VALUES(?,?,?,?,?,?);
"""

cursor.executemany(tickect_sql,ticket_details)
conn.commit()
print("details done")

cursor.execute("""
DELETE FROM tickets 
WHERE status  IN ('spam' , 'duplicate')

""")

print(pd.read_sql_query("SELECT * FROM tickets",conn).to_string(index=False))
conn.commit()

                                        #    QUES 18


cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
user_id INTEGER PRIMARY KEY ,
username TEXT UNIQUE,
bio TEXT,
followers_count INTEGER,
is_verified INTEGER
)
""")

conn.commit()
print("successfull")

user_detail=[(101,"jaee","hello",20000,1),
             (102,"ashmi","hey",12000,0),
             (103,"tanuja","yoo",30000,1),
             (104,"bhumika","bye",400,0),
             (105,"anushka","welcome",2100,1)]

user_sql=("""
INSERT INTO users(user_id,username,bio,followers_count,is_verified)VALUES(?,?,?,?,?);
""")

cursor.executemany(user_sql,user_detail)
conn.commit()
print("details done ")

cursor.execute("""
SELECT * FROM users 
WHERE is_verified =  1 
AND followers_count >10000

""")
result=cursor.fetchall()
print(result)

cursor.execute("""
UPDATE users 
SET followers_count=followers_count+100
WHERE username = "jaee"
""")

print(pd.read_sql_query("SELECT * FROM users",conn).to_string(index=False))
conn.commit()
cursor.execute("""
DELETE FROM users 
WHERE is_verified = 0

""")
print(pd.read_sql_query("SELECT * FROM users",conn).to_string(index=False))
conn.commit()


                              # QUES 19 

cursor.execute("""
CREATE TABLE IF NOT EXISTS pharmacy_stock(
batch_no TEXT PRIMARY KEY ,
medicine_name TEXT , 
units_in_pack INTEGER,
unit_price REAL ,
expiry_date TEXT
);
""")

conn.commit()
print("successfull")

medicine_details = [
    ("A101", "Paracetamol", 40, 50, "2026-11-15"),
    ("A102", "xyz", 20, 130, "2026-12-10"),
    ("A103", "abc", 25, 90, "2027-03-20"),
    ("A104", "sdf", 11, 140, "2026-10-20"),
    ("A105", "rgf", 21, 70, "2026-08-25"),
    ("A106", "Ome", 30, 120, "2027-01-15")
]

medi_sql=("""
INSERT INTO pharmacy_stock(batch_no,medicine_name,units_in_pack,unit_price,expiry_date)VALUES(?,?,?,?,?);

""")

cursor.executemany(medi_sql,medicine_details)
conn.commit()
print("details done")


cursor.execute("""
SELECT * FROM pharmacy_stock
WHERE expiry_date<'2026-12-31'

""")
result=cursor.fetchall()
for i in result:
 print(i)

cursor.execute("""
UPDATE pharmacy_stock
SET unit_price = unit_price * 0.70
WHERE expiry_date >= '2026-10-05'
AND expiry_date <= '2027-01-05';
""")
print(pd.read_sql_query("SELECT * FROM pharmacy_stock",conn).to_string(index=False))

cursor.execute("""
DELETE FROM pharmacy_stock
WHERE expiry_date < '2026-10-05';
""")
print(pd.read_sql_query("SELECT * FROM pharmacy_stock",conn).to_string(index=False))



                     #   QUES 20 


cursor.execute("""
CREATE TABLE IF NOT EXISTS conference_passes (
pass_id INTEGER PRIMARY KEY ,
attendee_name  TEXT , 
pass_type TEXT CHECK(pass_type IN ('Standard','VIP','Speaker')),
amount REAL
);
""")
conn.commit()
print("successfull")

pass_details = [
    (1, "jaee", "Standard", 1600),
    (2, "ashmi", "VIP", 5000),
    (3, "tanuja", "Standard", 2500),
    (4, "bhumika", "Speaker", 0),
    (5, "anushka", "VIP", 3200),
    (6, "shruti", "Standard", 1300)
]
p_sql="""
INSERT INTO conference_passes(pass_id,attendee_name,pass_type,amount)VALUES(?,?,?,?);

"""
cursor.executemany(p_sql,pass_details)
conn.commit()
print("details done ")

cursor.execute("""
SELECT
    pass_type,
    SUM(amount) AS total_earnings,
    COUNT(*) AS total_attendee 

FROM conference_passes
GROUP BY pass_type;
""")
conn.commit()

for i in cursor.fetchall():
 print(i)

# update
cursor.execute("""
UPDATE conference_passes
SET pass_type = "VIP" ,
    amount = amount+100
WHERE pass_type = "Standard";


""")
print(pd.read_sql_query("SELECT * FROM conference_passes",conn).to_string(index=False))
conn.commit()

#DELETE 

cursor.execute("""
DELETE FROM conference_passes
WHERE attendee_name = "tanuja"

""")
print(pd.read_sql_query("SELECT * FROM conference_passes",conn).to_string(index=False))
conn.commit()


                         #    QUES 21


cursor.execute("""
CREATE TABLE IF NOT EXISTS milestone(
milestone_id INTEGER PRIMARY KEY,
project_name TEXT,
milestone_amount REAL,
due_date TEXT,
is_approved INTEGER

);

""")

conn.commit()
print("successfull")

milestone_details = [
    (1, "Website Development", 40000, "2026-09-13", 1),
    (2, "Mobile App", 35000, "2026-10-10", 1),
    (3, "AI Chatbot", 20000, "2026-08-10", 0),
    (4, "Website", 60000, "2026-11-15", 0),
    (5, "Data Analytics Project", 30000, "2026-09-30", 1)
]

m_sql="""
INSERT INTO milestone(milestone_id,project_name,milestone_amount,due_date,is_approved)VALUES(?,?,?,?,?);

"""

cursor.executemany(m_sql,milestone_details)
conn.commit()
print("details done")

cursor.execute("""
SELECT *
FROM milestone
WHERE is_approved = 1;
""")

result = cursor.fetchall()

for i in result:
    print(i)

#update 

cursor.execute("""
UPDATE milestone 
SET is_approved = 1 
WHERE milestone_id = 4;

""")
print(pd.read_sql_query("SELECT  * FROM milestone",conn).to_string(index=False) )

#DELETE 

cursor.execute("""
DELETE FROM milestone 
WHERE is_approved = 0 

""")
print(pd.read_sql_query("SELECT * FROM milestone",conn).to_string(index=False))


                             #   QUES 22


cursor.execute("""
CREATE TABLE IF NOT EXISTS isurance_poliicies(
    policy_no TEXT PRIMARY KEY,
    holder_name TEXT,
    category TEXT,
    coverage_amount REAL,
    premium REAL,
    claims_filed INTEGER DEFAULT 0,
    coverage_date TEXT
    );
""")
conn.commit()
print("successfull")


ins_details = [
    ("A101", "Jaee", "Health", 500000, 15000, 0, "2028-05-10"),
    ("A102", "Ashmi", "Auto", 800000, 22000, 1, "2027-08-15"),
    ("A103", "Tanuja", "Home", 1200000, 18000, 0, "2010-06-20"),
    ("A104", "Bhumika", "Health", 700000, 20000, 0, "2029-01-10"),
    ("A105", "Anushka", "Auto", 600000, 16000, 2, "2018-04-12")
]

ins_sql="""
INSERT INTO  isurance_poliicies(policy_no,holder_name,category,coverage_amount,premium,claims_filed,coverage_date)VALUES(?,?,?,?,?,?,?);
"""
cursor.executemany(ins_sql,ins_details)
conn.commit()
print("details done")

cursor.execute("""
SELECT * FROM  isurance_poliicies 
WHERE claims_filed = 0

""")
result=cursor.fetchall()
for i in result :
 print(i)

#update

cursor.execute("""
UPDATE isurance_poliicies
SET claims_filed = claims_filed+1,
     premium= premium*1.10
WHERE category= "Health"
AND policy_no = "A101"

""")
print(pd.read_sql_query("SELECT * FROM isurance_poliicies",conn).to_string(index=False))

cursor.execute("""
DELETE FROM isurance_poliicies
WHERE coverage_date < date('now', '-7 years');
""")

conn.commit()
print(pd.read_sql_query("SELECT * FROM isurance_poliicies",conn).to_string(index=False))


                                 #   QUES 23

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders(
po_number INTEGER PRIMARY KEY,
vender_name TEXT,
order_value REAL,
order_status TEXT,
delivery_date TEXT
);
""")
conn.commit()
print("successfull")

po_details = [
    (101, "Tata Motors", 25000, "Pending", "2026-10-15"),
    (102, "Mahindra", 8500, "Submitted", "2026-10-10"),
    (103, "Bajaj Manufacturing", 18000, "Pending", "2026-10-08"),
    (104, "ABC Manufacturing", 12000, "Submitted", "2026-10-20"),
    (105, "XYZ Industries", 7000, "Rejected", "2026-10-12")
]

o_sql="""
INSERT INTO orders(po_number,vender_name,order_value,order_status,delivery_date)VALUES(?,?,?,?,?);

"""

cursor.executemany(o_sql,po_details)
conn.commit()
print("details done")

#Display all pending purchase orders where `order_value` exceeds $10,000, sorted by `delivery_date`.

cursor.execute("""
SELECT * FROM orders
WHERE order_status = "Pending"
AND order_value>10000
ORDER BY delivery_date 


""")
info=cursor.fetchall()
for i in info:
 print(i)

 #[Update]:** Change `order_status` from 'Submitted' to 'Approved' for orders that have cleared managerial audit.

cursor.execute("""
UPDATE orders 
SET order_status = "Submitted"
WHERE order_status = "Approved"
AND po_number = 102
""")
print(pd.read_sql_query("SELECT * FROM orders",conn).to_string(index=False))

#[Delete]:** Remove all purchase orders that were rejected by procurement before dispatch.

cursor.execute("""
DELETE FROM orders
WHERE order_status = "Rejected"
""")
print(pd.read_sql_query("SELECT * FROM orders",conn).to_string(index=False))


                                                #    QUES 24
# [Create - DDL]:** Create a `donations` table: `donation_id` (PK), `donor_name` (TEXT), `campaign_name` (TEXT), `amount` (REAL, CHECK amount > 0), and `is_tax_exempt` (INT).

cursor.execute("""
CREATE TABLE IF NOT EXISTS donation(
donation_id INTEGER PRIMARY KEY ,
donor_name TEXT,
campaign_name TEXT,
amount REAL CHECK (amount>0),
is_tax_exempt INteger 

);

""")
conn.commit()
print("successfull")

donation_details = [
    (1, "Jaee", "Clean Water", 1000, 0),
    (2, "Ashmi", "Child Literacy", 500, 0),
    (3, "Tanuja", "Clean Water", 750, 0),
    (4, "Bhumika", "Disaster Relief", 1200, 0),
    (5, "Test User", "Clean Water", 100, 0),
    (6, "Anushka", "Child Literacy", 300, 0)
]

donation_sql="""
INSERT INTO donation(donation_id,donor_name,campaign_name,amount,is_tax_exempt)VALUES(?,?,?,?,?);

"""
cursor.executemany(donation_sql,donation_details)
conn.commit()
print("details done")

#[Read]:** Calculate total funding raised and average donation value for the 'Clean Water' campaign
cursor.execute("""
SELECT
    SUM(amount) AS total_funding,
    AVG(amount) AS average_donation
FROM donation
WHERE campaign_name = "Clean Water";
""")
info=cursor.fetchall()
for i in info :
 print(i)

#[Update]:** Update `is_tax_exempt` to 1 for all contributions where `amount >= 500`

cursor.execute("""
UPDATE donation 
SET is_tax_exempt = 1
WHERE amount>=500;

""")
print(pd.read_sql_query("SELECT * FROM donation",conn).to_string(index=False))

# [Delete]:** Delete mock or test donations entered during payment gateway integration testing (`donor_name LIKE '%Test%'`).

cursor.execute("""
DELETE FROM donation
WHERE donor_name LIKE '%Test%';
""")
print(pd.read_sql_query("SELECT * FROM donation",conn).to_string(index=False))


#                                                         QUES 25


# CREATE TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS device_registry(
    device_mac TEXT PRIMARY KEY,
    device_type TEXT,
    battery_percentage INTEGER,
    firmware_version TEXT,
    is_online INTEGER,
    offline_since TEXT,
    CHECK(battery_percentage >= 0 AND battery_percentage <= 100)
);
""")
conn.commit()
print("table created successfully")


# INSERT

device_details = [
    ("AA:BB:CC:DD:01", "Thermostat", 65, "v2.1.0", 1, None),
    ("AA:BB:CC:DD:02", "Motion Detector", 15, "v2.2.0", 1, None),
    ("AA:BB:CC:DD:03", "Smart Lock", 60, "v2.3.0", 1, None),
    ("AA:BB:CC:DD:04", "Smart Lock", 12, "v2.3.0", 1, None),
    ("AA:BB:CC:DD:05", "Motion Detector", 8, "v2.1.5", 0, "2026-01-01"),
    ("AA:BB:CC:DD:06", "Thermostat", 45, "v2.2.1", 0, "2026-10-01")
]

device_sql = """
INSERT INTO device_registry
(device_mac, device_type, battery_percentage, firmware_version, is_online, offline_since)
VALUES (?, ?, ?, ?, ?, ?);
"""

cursor.executemany(device_sql, device_details)
conn.commit()
print("details done")


# READ: Identify online devices with critically low battery

cursor.execute("""
SELECT * FROM device_registry
WHERE is_online = 1
AND battery_percentage < 20;
""")

info = cursor.fetchall()

for i in info:
    print(i)


# UPDATE: Update firmware_version for online Smart Lock units

cursor.execute("""
UPDATE device_registry
SET firmware_version = "v2.4.1"
WHERE device_type = "Smart Lock"
AND is_online = 1;
""")

conn.commit()
print("firmware updated successfully")

print(pd.read_sql_query(
    "SELECT * FROM device_registry", conn
).to_string(index=False))


# DELETE: Remove devices offline for more than 180 days

cursor.execute("""
DELETE FROM device_registry
WHERE is_online = 0
AND offline_since < date('now', '-180 days');
""")

conn.commit()
print("old offline devices deleted successfully")

print(pd.read_sql_query(
    "SELECT * FROM device_registry", conn
).to_string(index=False))
