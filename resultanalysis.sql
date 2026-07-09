CREATE DATABASE DB;
USE DB;

CREATE TABLE Students(
    Roll_No INT PRIMARY KEY,
    Name VARCHAR(50),
    Department VARCHAR(20)
);

CREATE TABLE Marks(
    Roll_No INT,
    Python INT,
    SQL_Marks INT,
    ML INT,
    FOREIGN KEY(Roll_No) 
    REFERENCES Students(Roll_No)
);

select* from students;
select*from marks;