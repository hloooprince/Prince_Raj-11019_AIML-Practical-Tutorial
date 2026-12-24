% Practical 6: Breadth-First Search (BFS) Shortest Path
edge(a, b). edge(a, c). edge(b, d). edge(c, d). edge(c, e). edge(d, f). edge(e, f).

bfs([[Goal|Path]|_], Goal, Result) :- reverse([Goal|Path], Result).
bfs([[Node|Path]|Rest], Goal, Result) :-
    findall([Next,Node|Path], (edge(Node, Next), \+ member(Next, [Node|Path])), NewPaths),
    append(Rest, NewPaths, Queue),
    bfs(Queue, Goal, Result).

shortest_path(Start, Goal, Path) :- bfs([[Start]], Goal, Path).
% Query: ?- shortest_path(a, f, P).
