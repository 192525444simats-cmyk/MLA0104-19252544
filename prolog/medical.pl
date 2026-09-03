condition(high_temp,flu).
condition(runny_nose,cold).
condition(severe_headache,migraine).
condition(abdominal_pain,gastritis).

identify(Sign,Illness):-
    condition(Sign,Illness).
