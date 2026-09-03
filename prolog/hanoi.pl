move(1,Src,Dst,_):-
    write('Transfer disk from '),
    write(Src),
    write(' to '),
    writeln(Dst).

move(N,Src,Dst,Aux):-
    N>1,
    N1 is N-1,
    move(N1,Src,Aux,Dst),
    move(1,Src,Dst,Aux),
    move(N1,Aux,Dst,Src).
