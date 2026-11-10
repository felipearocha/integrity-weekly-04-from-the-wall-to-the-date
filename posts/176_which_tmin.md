# Which t-min Is in Your Database?

Monday 2026-12-07

A 2 inch drain line reads 2.3 mm. Is that 12 years of remaining life or 3? It depends on a number nobody has checked since the database was built.

Every remaining life is measured against a retirement thickness, and in most systems that field is a bare value: typed in years ago, copied from a similar line, or filled by a default.

Work the case. NPS 2 carbon steel, 60.3 mm outside diameter, design pressure 2.0 MPa, allowable stress 138 MPa. The pressure design thickness from the B31.3 formula is 2.0 x 60.3 / (2 x (138 + 0.8)), which is 0.43 mm. Under half a millimetre holds the pressure.

It does not hold the pipe. A small line also carries its own weight, its contents, a valve and the occasional boot between supports. That is what a structural minimum is for, and for this size a site default of about 1.8 mm is common.

Now the reading. At 0.15 mm/yr, 2.3 mm against 0.43 gives 12.5 years. Against 1.8 it gives 3.3 years, and under four years of remaining life the next reading is two years away at most. Same pipe, same reading, same rate.

API 570 7.6 does not leave the choice open: "The required thickness of a pipe shall be the greater of the pressure design thickness or the structural minimum thickness."

The usual failure is not a wrong calculation. It is a field that does not say which of the two it holds, so nobody can check it. When a CML is reported 0.5 mm above t-min, the first question should be: which t-min?

What I would store beside every retirement thickness: its basis, the design conditions used, who set it and when.

One query for Monday: list the small bore CMLs whose t-min is below 1 mm.

Does your database record the basis of each t-min, or only the value?

## Requirements quoted

> "The required thickness of a pipe shall be the greater of the pressure design thickness or the structural minimum thickness."
>
> API 570, 7.6

## Note

Reference: API 570, 4th Edition (2016), 7.6 Required Thickness Determination; the interval rule is in 6.3.3. Pressure design per ASME B31.3 304.1.2 with E and W of 1 and Y of 0.4. The 138 MPa allowable stress and the 1.8 mm structural default are assumed inputs for the example.
