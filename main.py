import psycopg

connection = psycopg.connect("dbname=test_db")
cursor = connection.cursor()

cursor.execute("""
	CREATE TABLE IF NOT EXIST users (
		id SERIAL PRIMARY KEY,
		name TEXT NOT NULL,
		email TEXT UNIQUE NOT NULL
	);
""")

try:
	cursor.execute(
		"INSERT INTO USERS (name, email) VALUES (%s, %s);",
		("Jone Dou", "jonedou@example.com")
		)
	print("the member has added sucsessfuly")
exept psycopg.errors.UniqueViolation:
	print("this member exists")
connection.commit()
cursor.execute("SELECT * FROM users;")
all_users = cursor.fetchall()
print("/n--- The list of all members inside the db ---")

for user in all_users:
	print(f"ID: {user[0]} | Name: {user[1]} | Email: {user[2]}")

cursor.close()
connection.close()
