# The Outlet Pressure Looked Safe. The Valve Was Cavitating.

Wednesday 2026-12-09

![The Outlet Pressure Looked Safe. The Valve Was Cavitating.](../media/178_cavitating_valve.png)

A level control valve on hot condensate sounds like it is passing gravel. The CML one metre downstream reads full wall. Both are true.

Work the case. Water at 150 C has a vapor pressure of about 4.8 bar absolute. The valve takes it from 12 bar to 5.5 bar, both absolute. Outlet pressure is above vapor pressure, so the usual check says no flashing, no problem.

The check is in the wrong place. Inside the valve the flow accelerates through the trim and the pressure dips below the outlet value before it recovers. For a globe valve with a pressure recovery factor of 0.9, a first estimate of the lowest pressure is 12 minus 6.5 / 0.81, about 4.0 bar. That is under 4.8, so the liquid starts to boil in the trim. Then the pressure recovers to 5.5 and the bubbles collapse against metal just downstream.

That collapse is cavitation, and it explains the clean CML. API 571 3.16.7 warns that "since the damage is normally highly localized, it might be difficult to pinpoint the location of the damage". The loss is in the valve body, the outlet reducer and the first diameters of pipe. A reading a metre away can easily be beyond it.

The other usual move is a harder alloy. API 571 3.16.6: "Resistance to cavitation damage may not be significantly improved by a material change." The fix is hydraulic: a trim that drops the pressure in stages, more back pressure, or a cooler liquid.

What to do:

Listen. Gravel noise at a liquid valve is a finding.

Run the pressure dip calculation for liquid valves near their boiling point, at minimum flow as well as normal.

Put the examination where the damage is: valve body and outlet fitting, by scan or radiography.

Which of your control valves drop hot liquid to just above its vapor pressure?

## Requirements quoted

> "since the damage is normally highly localized, it might be difficult to pinpoint the location of the damage"
>
> API 571, 3.16.7

> "Resistance to cavitation damage may not be significantly improved by a material change."
>
> API 571, 3.16.6

## Note

Reference: API 571, 3rd Edition (2020), 3.16 Cavitation. The pressure dip uses the standard liquid pressure recovery factor from control valve sizing, with 0.9 taken as a typical globe valve value. The case is illustrative.
