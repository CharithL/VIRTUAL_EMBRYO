# After R06: what to test next (survey, 20 Dec 2026 04:20–04:24 UTC)

**What R06 showed.** The adaptive switch M6 was fooled by measurement noise: two noisy points often look like slowing or reversal. Choosing one shape per unit from three points is fragile.

**Method for R07.** Forecast combination: the equal-weight mean of M0, M1 and M2 (M7). Averaging forecasts from different models is a well-established way to reduce error when no single model is right in every phase (Bates and Granger 1969; Clemen 1989 review; the "forecast combination puzzle"). Given R01–R06 (slowing best when growth levels off, line during steady growth, hold for noisy counts), an average should rarely be the worst and may beat the line and hold on mixed data. Declared before any new data.

**Data for R07.** Still no reachable neural series. R07 uses craniofacial growth in children: `nlme::Orthodont` (Potthoff and Roy 1964), the distance from the pituitary to the pterygomaxillary fissure measured at ages 8, 10, 12 and 14 in 27 children (16 boys, 11 girls); CSV mirrored on GitHub in vincentarelbundock/Rdatasets. One forecast per child (age 14 from 8, 10, 12). Not neural.
