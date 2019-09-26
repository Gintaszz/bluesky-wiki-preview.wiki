# Optimization through Vectorized Operations
Aircraft data is vectorized in Bluesky. This means that many arrays exist in the program that contain the current state of all aircraft. Over 100 different aircraft parameters are tracked during any simulation. These include position and velocity information, but also the local air pressure and the airport of destination.

To give a visual example of the aircraft data structure:

<table>
<tr><th>Aircraft Name </th><th> Altitude </th><th> Vertical Speed </th> </tr> 
<tr><td>

|--|--|
|KLM01|
|TUD19|
|CNS03|
|ATM77|
|JBM90|

</td><td>
|--|
|123.45|
|234.56|
|000.00|
|1357.7|
|2468.00|
</td><td>
|--|
|0.00|
|0.00|
|0.00|
|0.00|
|0.00|
</td></tr> </table>