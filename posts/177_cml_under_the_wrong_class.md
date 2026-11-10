# The CML That Was Filed Under the Wrong Class

Tuesday 2026-12-08

[177_cml_under_the_wrong_class.mp4](../media/177_cml_under_the_wrong_class.mp4)

A CML just after a letdown valve reads 3.6 mm. Under one piping class it has 1.3 mm of margin. Under the other it is 0.4 mm too thin.

Take the invented sheet in the video: high pressure separator, letdown valve, flash drum, pump. Upstream of the valve the line is class D1A, designed for 10 MPa. Downstream it is a 4 inch line in class B1A, designed for 2 MPa.

Work the limits for 4 inch pipe. At 10 MPa, the B31.3 pressure design thickness is 10 x 114.3 / (2 x (138 + 4)), about 4.0 mm. At 2 MPa the same formula gives 0.8 mm, so a structural minimum governs, say 2.3 mm.

On paper the class changes at the valve. In many designs the high pressure class carries on to the downstream block valve, because that valve can be closed against full upstream pressure. The spool in between belongs to the high side. If the line list was typed by hand and that spool inherited the downstream class, its CMLs are judged against 2.3 mm when they need 4.0. It is also the spool that sees flashing flow.

API 570 5.6.2 says CMLs should be established "immediately upstream and downstream of piping material changes (e.g. spec breaks)". A class break with no material change earns the same attention: the limit changes there.

What I have automated is the first half of the fix. The extraction pulls size and piping class out of every line number as separate fields: seven lines and two classes on this sheet. Limits can then be assigned by size and class, and the breaks show up in a table.

The second half is not automatic. Someone has to confirm the physical joint where the class changes, and set the limit for each CML near it.

This week: list the CMLs within one spool of a valve that drops pressure across a class change, and check which t-min each one carries.

Where do size and class in your thickness database come from?

## Requirements quoted

> "immediately upstream and downstream of piping material changes (e.g. spec breaks)"
>
> API 570, 5.6.2

## Note

Invented sheet and example values: no real plant, tags or data. Reference: API 570, 4th Edition (2016), 5.6.2 for CML location and 7.6 for required thickness. Pressure design per ASME B31.3 304.1.2 with an assumed allowable stress of 138 MPa.
