sign(high_temp).
sign(sneezing).
sign(body_pain).

influenza :-
    sign(high_temp),
    sign(sneezing).

viral_infection :-
    sign(high_temp),
    sign(body_pain).

common_cold :-
    sign(sneezing).

treatment(influenza, paracetamol).
treatment(viral_infection, rest).
treatment(common_cold, antihistamine).
