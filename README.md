REGRAS - SEEDS:

|--- groove <= 5.59
|   |--- area <= 13.11
|   |   |--- asymmetry <= 3.24
|   |   |   |--- groove <= 5.07
|   |   |   |   |--- class: 1
|   |   |   |--- groove >  5.07
|   |   |   |   |--- class: 3
|   |   |--- asymmetry >  3.24
|   |   |   |--- groove <= 4.83
|   |   |   |   |--- class: 1
|   |   |   |--- groove >  4.83
|   |   |   |   |--- class: 3
|   |--- area >  13.11
|   |   |--- asymmetry <= 6.86
|   |   |   |--- compactness <= 0.91
|   |   |   |   |--- class: 1
|   |   |   |--- compactness >  0.91
|   |   |   |   |--- class: 1
|   |   |--- asymmetry >  6.86
|   |   |   |--- class: 3
|--- groove >  5.59
|   |--- asymmetry <= 2.07
|   |   |--- groove <= 6.03
|   |   |   |--- class: 1
|   |   |--- groove >  6.03
|   |   |   |--- class: 2
|   |--- asymmetry >  2.07
|   |   |--- class: 2

---

REGRAS - CANCER:
|--- mean concave points <= 0.05
|   |--- worst radius <= 16.83
|   |   |--- radius error <= 0.63
|   |   |   |--- worst smoothness <= 0.18
|   |   |   |   |--- class: 1
|   |   |   |--- worst smoothness >  0.18
|   |   |   |   |--- class: 0
|   |   |--- radius error >  0.63
|   |   |   |--- compactness error <= 0.01
|   |   |   |   |--- class: 0
|   |   |   |--- compactness error >  0.01
|   |   |   |   |--- class: 1
|   |--- worst radius >  16.83
|   |   |--- mean texture <= 16.19
|   |   |   |--- class: 1
|   |   |--- mean texture >  16.19
|   |   |   |--- worst fractal dimension <= 0.06
|   |   |   |   |--- class: 1
|   |   |   |--- worst fractal dimension >  0.06
|   |   |   |   |--- class: 0
|--- mean concave points >  0.05
|   |--- worst texture <= 20.40
|   |   |--- worst perimeter <= 119.65
|   |   |   |--- class: 1
|   |   |--- worst perimeter >  119.65
|   |   |   |--- class: 0
|   |--- worst texture >  20.40
|   |   |--- worst area <= 718.65
|   |   |   |--- worst texture <= 25.92
|   |   |   |   |--- class: 1
|   |   |   |--- worst texture >  25.92
|   |   |   |   |--- class: 0
|   |   |--- worst area >  718.65
|   |   |   |--- class: 0
