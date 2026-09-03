person(plato).

can_die(X):-
    person(X).

goal:-
    can_die(plato),
    write('Plato is mortal.'),
    nl.
