# Why the Short Term Rate Changes Every Year

Thursday 2026-12-10

![Why the Short Term Rate Changes Every Year](../media/179_short_term_rate_noise.png)

The short term rate on one CML was 0.02 mm/yr last year, 0.28 this year, and negative the year before. Nothing changed in the process.

So what is it measuring? Mostly the gauge. A two point rate is a difference of two readings divided by time. When the interval is short, the scatter of the readings is larger than the metal lost between them, and the rate is noise with units.

You can put a number on it cheaply. Read a sample of CMLs twice on the same day, with two technicians. Nothing corroded in between, so every difference is measurement. The code on the image does this for twelve synthetic pairs.

The scatter on one reading comes out at plus or minus 0.21 mm at two sigma. The noise on a two point rate follows: readings one year apart, 0.297 mm/yr. Two years, 0.149. Five years, 0.059. Ten years, 0.030.

Now put real corrosion against that. If the wall is losing 0.05 mm/yr, the loss does not clear the noise until the readings are 5.9 years apart. Annual readings on that CML will keep producing rates anywhere from zero to several times the truth, and each one moves an inspection date.

API 510 7.1.2 gives the same caution for new service, pointing to the "statistical variation in thickness readings taken in short interval, which may suggest a corrosion rate that is not truly indicative of the environment".

What to do with it:

Measure your own repeatability once. It takes a day.

Do not let a rate from too short an interval set a date on its own. Use the long term rate or a fit, and say why.

If you need a rate quickly, improve repeatability: marked points, one procedure, several readings per point.

Has your program ever measured its own repeatability?

## Requirements quoted

> "statistical variation in thickness readings taken in short interval, which may suggest a corrosion rate that is not truly indicative of the environment"
>
> API 510, 7.1.2

## Note

Runs as shown, standard library only; the pairs are synthetic. Reference: API 510, 11th Edition (2022), 7.1.2. The floor is optimistic: readings years apart also differ in gauge, calibration and exact position.
