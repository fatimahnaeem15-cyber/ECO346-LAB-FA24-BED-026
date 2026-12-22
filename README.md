# ECO346 Quiz 4 and Lab Exam, Part II (FA24-BED-026)

Language: Python (pandas, geopandas, mapclassify, matplotlib). Run `python code/q13_w2.py` (world change, writes the Robinson figure) and `python code/q14_d2.py` (district change, writes the seven-class figure) from the repo root; each script prints the numbers for its question. All files are read from the course repository links.

N = 026. Focus country: k = 26, **Bolivia**. Focus district: k = 26, **Shangla**. World change: N is even, so **W2**. District change: 26 mod 3 = 2, so **D2**.

## Q13. World change W2: another projection

The 2023 remittances map is redrawn in Robinson (ESRI:54030) beside the Equal Earth version, with the same palette and the same classes.

![Robinson beside Equal Earth](figures/fig_w2_robinson_vs_equal_earth.svg)

Share of total area by continent, Antarctica excluded (%):

| Continent | Equal Earth | Robinson |
|---|---|---|
| Asia | 23.1 | 21.9 |
| Africa | 22.2 | 19.2 |
| North America | 18.1 | 20.9 |
| Europe | 17.1 | 20.7 |
| South America | 13.2 | 11.5 |
| Oceania | 6.3 | 5.7 |

- Africa's share in Robinson: **19.2%**
- Europe's share in Robinson: **20.7%**
- Bolivia's area in Robinson divided by its area in Equal Earth: **0.85** (0.8464 before rounding)

*Comparison with my prediction (85 words):*
I was right on both counts. Bolivia's area in Robinson is 0.85 of its Equal Earth area, and Africa's share fell from 22.2% to 19.2% while Europe's rose from 17.1% to 20.7%. Robinson is a compromise projection: it keeps no property exactly, shrinks the tropics and inflates the high latitudes, though far more mildly than Mercator. The Chapter 7 idea is that every projection chooses what to distort, so a choropleth, where colour is read by area, needs an equal-area projection such as Equal Earth.

## Q14. District change D2: more classes

The Assignment 4 Fisher-Jenks map of foreign remittances (five classes) is shown beside a seven-class version. Gilgit-Baltistan, Azad Jammu and Kashmir and the five unsurveyed Balochistan districts are gray and labeled "not surveyed". Hatching marks the 7 districts with fewer than 50 households.

![Five classes beside seven classes](figures/fig_d2_five_vs_seven_classes.svg)

- Seven-class Fisher-Jenks break values (upper limit of each class): **1.46, 4.16, 9.57, 15.84, 23.79, 30.02, 37.68**
- Class sizes: 60, 21, 20, 14, 5, 4, 2 districts
- Shangla: share 10.1%, 58 households, seven-class class **4** (it was class 3 of 5)

*Comparison with my prediction (84 words):*
I expected the extra classes to split the big lowest group and to move Shangla up a class. Both happened: the lowest class shrank from 71 to 60 districts, and Shangla moved from class 3 of 5 to class 4 of 7, although its share stayed at 10.1%. The top three classes now hold only 5, 4 and 2 districts. The Chapter 7 idea is that the number of classes and the break values are design choices that change the story the map tells.
