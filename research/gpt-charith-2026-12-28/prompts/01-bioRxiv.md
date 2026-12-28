# CHARITH — Find computational models of developmental biology and virtual cells on bioRxiv

Search bioRxiv through the date of your review. Find computational models that could predict how a developing cell, tissue or nervous system changes over time. CHARITH’s first milestone is human development through day 56 after fertilization. Its longer-term goal is to understand how neural wiring, movement and sensory experience enable learning.

Start with CytoBridge, Devo, Dynamic Landscape Analysis, Telen-NOCAP, CITE-VAE, AIDO Cell, Looped X-Cell, PING, stVCR and veloAgent. Use these as search leads, including when their original papers appeared elsewhere. Search related terminology and follow references, citing papers and other work from the same groups. Look for newer versions, journal publications, corrections and withdrawals.

Prioritize models linking at least two of these quantities — RNA expression, local protein abundance, molecular gradients, cell position, growth-cone movement, branch fate, synaptic function, electrical activity, movement and retained learning. Include partial solutions with strong experimental validation.

For each promising paper, inspect the methods and results. Determine whether it forecasts a later measurement, reconstructs an intermediate state using future observations, or predicts a different measurement at the same time. Identify which specimens, stages and perturbations were withheld. Check whether gene selection or other preprocessing used the test outcomes.

Return a ranked table with model, DOI, version, organism, developmental age, inputs, outputs, prediction horizon, validation split, numerical result, strongest baseline, limitations, code, data and weights. Identify the ten most useful additions and explain which CHARITH assumption each could test. Include negative findings and a search log. Distinguish full-text reviews from abstract-only assessments. Do not run simulations or design a new architecture.
