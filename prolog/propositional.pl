edible(rice).
edible(vegetable).

enjoys(ram, cashews).

consumes(ravi, cashews).
breathing(ravi).

consumes(peter, X) :-
    consumes(ravi, X).

enjoys(ram, X) :-
    edible(X).

edible(X) :-
    consumes(_, X),
    \+ toxic(X).

toxic(arsenic).
