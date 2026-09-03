sunny.
dry_ground :- sunny.
dusty :- dry_ground.

forward :-
    dry_ground,
    dusty,
    write('Forward chaining successful.'),
    nl.
