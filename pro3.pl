teaches(john,math).
teaches(jane,english).
teaches(bob,science).
teaches(sue,history).
teaches(tom,art).


takes(alice,math).
takes(alice,science).
takes(mom,his).
takes(rig,social).
takes(ramu,maths).
takes(jimmy,mummy).
relation(X,Y):-teaches(X,Z).
teaching(Z,A):-takes(Z,A).



