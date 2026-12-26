# Write your MySQL query statement below
SELECT p.firstName, p.lastName, city, state
FROM Person p
LEFT JOIN Address ON p.personId = Address.personId

