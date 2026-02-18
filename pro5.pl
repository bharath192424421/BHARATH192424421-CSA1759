planet(mercury,rocky,small,hot,closest_to_sun).
planet(venus,rocky,small,hot,sec_closest_to_sun).
planet(earth,rocky,medium,temperature,thi_closest_to_sun).
planet(mars,rocky,small,clod,four_closest_to_sun).
planet(jupiter,gas_gaint,large,cold,five_closest_to_sun).
planet(sarturn,gas_gaint,large,cold,six_closest_to_sun).
planet(uranus,ice_gaint,large,cold,sev_closest_to_sun).
planet(neptune,ice_gaint,large,cold,eig_closest_to_sun).

planet_properties(Name, Type, Size, Temp, Pos):-
    planet(Name, Type, Size, Temp, Pos).





