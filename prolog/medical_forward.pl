sign(high_temp).
sign(sneezing).
sign(body_pain).

illness(influenza) :-
    sign(high_temp),
    sign(sneezing).

illness(viral_infection) :-
    sign(high_temp),
    sign(body_pain).

treatment(influenza, paracetamol).
treatment(viral_infection, rest).

diagnose :-
    illness(D),
    write('Illness Detected: '),
    write(D),
    nl,
    treatment(D,M),
    write('Recommended Treatment: '),
    write(M),
    nl.
