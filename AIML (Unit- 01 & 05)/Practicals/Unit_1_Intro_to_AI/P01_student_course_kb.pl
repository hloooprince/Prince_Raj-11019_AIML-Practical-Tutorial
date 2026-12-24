% Practical 1: Student-Course Knowledge Base (Prolog)
enrolled(alice, ai).
enrolled(alice, dbms).
enrolled(bob, ai).
enrolled(charlie, os).

likes(alice, python).
likes(bob, prolog).

course_student(C, S) :- enrolled(S, C).
% Query: ?- enrolled(alice, C).  |  ?- course_student(ai, S).
