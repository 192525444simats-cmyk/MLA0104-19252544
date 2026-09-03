citizen(brutus).
roman_born(brutus).

emperor(nero).

belongs_to(X) :-
    roman_born(X).

supports(X, nero) :-
    belongs_to(X).

supports(X, someone) :-
    citizen(X).

betrays(X, Y) :-
    emperor(Y),
    \+ supports(X, Y).
