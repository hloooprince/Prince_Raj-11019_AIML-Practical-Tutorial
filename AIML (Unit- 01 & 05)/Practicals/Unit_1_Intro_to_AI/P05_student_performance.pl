% Practical 5: Student Performance Classification
marks(alice, 88).
marks(bob, 62).
marks(charlie, 34).

classify(S, topper) :- marks(S, M), M >= 75.
classify(S, average) :- marks(S, M), M >= 40, M < 75.
classify(S, fail) :- marks(S, M), M < 40.
% Query: ?- classify(S, Status).
