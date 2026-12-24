% Practical 4: College Timetable Knowledge Base
% schedule(Day, Time, Subject, Faculty, Room)
schedule(mon, '09:00', ai, dr_rao, 'R101').
schedule(mon, '10:00', dbms, prof_sharma, 'R102').
schedule(tue, '09:00', ml, dr_rao, 'R103').
schedule(wed, '11:00', os, prof_verma, 'R101').

teaches(F, S) :- schedule(_, _, S, F, _).
room_for(S, R) :- schedule(_, _, S, _, R).
% Query: ?- teaches(dr_rao, S).  |  ?- room_for(ai, R).
