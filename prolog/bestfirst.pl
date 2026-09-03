link(s,p).
link(s,q).
link(p,r).
link(q,t).
link(t,x).

best_first(From,To):-
    traverse(From,To).

traverse(To,To):-
    write(To),nl.

traverse(From,To):-
    write(From),
    write(' -> '),
    link(From,Mid),
    traverse(Mid,To).
