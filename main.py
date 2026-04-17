import sqlite3
import pandas as pd
database = 'database.sqlite'
conn = sqlite3.connect(database)
print('Opened data successfully')
tables = pd.read_sql("""SELECT * 
                    FROM sqlite_master
                    WHERE type='table';""", conn)
print(tables)
Match=pd.read_sql("""SELECT * FROM Match;""",conn)
print(Match.columns)
Venue=pd.read_sql("""SELECT * FROM Venue;""",conn)
print(Venue.columns)
City=pd.read_sql("""SELECT * FROM City""" , conn)
print(City.columns)
Team=pd.read_sql("""SELECT * FROM Team;""" , conn)
print(Team.columns)
#Joins Match + Venue + City + Team tables Shows: Season ID Match ID Venue Name City Name Winner Team Name 
join_tables=pd.read_sql("""SELECT Season_Id,
Match_Id,
v.Venue_Name,
c.City_Name,
t.Team_Name AS Winner
FROM Match
INNER JOIN Venue AS v ON Match.Venue_Id = v.Venue_Id
INNER JOIN City AS c ON v.City_Id = c.City_Id
INNER JOIN Team AS t ON Match.Match_Winner = t.Team_Id;
""", conn)
print(join_tables)

csk_tables=pd.read_sql(""" SELECT * FROM Match Where Team_1='CSK';""" , conn)