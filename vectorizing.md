# Optimization through Vectorized Operations
Aircraft data is vectorized in Bluesky. This means that many arrays exist in the program that contain the current state of all aircraft. Over 100 different aircraft parameters are tracked during any simulation. These include position and velocity information, but also the local air pressure and the airport of destination.

To give a visual example of the aircraft data structure:

|Aircraft Name| KLM01 | TUD02 | CNS03 | ATM04 | JBM05|
|--|--|--|--|--|--|

|Altitude\[m\]| 123.45 | 7000.00 | 505.26 | 5682.89 | 1357.91|

|Vertical Speed \[m/s\]| 24.12| 00.00 | 00.00 | -4.78 | 00.00|


| Aircraft Name || Altitude \[m\]|| Vertical speed \[m/s\]|
| ------------- |--|:-------------:|--| :-----:|
| KLM01      || 123.45 || 24.12 |
| TUD02      || 7000.00      ||   00.00 |
| CNS03      || 505.26       ||    00.00 |
| ATM04      || 5682.89      ||    -4.78 |
| JBM05      || 1357.91      ||    00.00 |