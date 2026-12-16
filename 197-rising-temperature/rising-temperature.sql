# Write your MySQL query statement below
select s.id
from weather s
join weather f
on datediff(s.recorddate,f.recorddate)=1
where s.temperature>f.temperature