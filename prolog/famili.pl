parent(rita,sam).
parent(raj,sam).
parent(rita,sue).
parent(raj,sue).
parent(sam,ken).
parent(sam,lea).

male(raj).
male(sam).
male(ken).

female(rita).
female(sue).
female(lea).

father(X,Y):-
    parent(X,Y),
    male(X).

mother(X,Y):-
    parent(X,Y),
    female(X).

grandparent(X,Z):-
    parent(X,Y),
    parent(Y,Z).

brother(X,Y):-
    parent(Z,X),
    parent(Z,Y),
    male(X),
    X \= Y.

sister(X,Y):-
    parent(Z,X),
    parent(Z,Y),
    female(X),
    X \= Y.
