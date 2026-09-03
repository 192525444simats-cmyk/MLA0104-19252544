avian(eagle).
avian(crow).
avian(dove).
avian(emu).
avian(kiwi).

flightless(emu).
flightless(kiwi).

flies(X) :-
    avian(X),
    \+ flightless(X).
