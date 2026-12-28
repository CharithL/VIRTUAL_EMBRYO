## The task

Screen biomedical abstracts for a project that is trying to CHAIN computational models of nervous-system development together. A model's output must become the next model's input, so the project needs papers that report a QUANTITATIVE relationship between a measured cause and a measured later effect.

The six interfaces the project needs:
1. RNA/gene expression -> local protein abundance or transport in a neuron
2. Receptor abundance or a molecular gradient -> growth-cone direction, turning angle or growth velocity
3. Synaptic state (puncta, synapse maturity, activity correlation) -> later axon extension, branch addition, branch stabilisation or branch elimination
4. Ion-channel expression -> membrane conductance, firing, or transmitter release
5. Motor-neuron or muscle electrical activity -> contraction force, muscle shortening or body movement
6. Repeated sensorimotor experience -> durable connectivity change or later learning ability

EVIDENCE GRADE - judge what the abstract actually reports, not what it claims:
a = a correlation between two measured variables
b = a group-level difference caused by a manipulation (mutant vs wild type, drug vs control)
c = a quantitative response function: a fitted slope, dose-response, transfer function, rate constant, or time constant WITH NUMBERS
d = a prediction made first, then tested against data withheld in advance
none = no quantitative relationship of any kind (reviews, methods papers, descriptive anatomy, pure expression patterns)

Set rel=yes only if the abstract reports a measured relationship serving one of the six interfaces. Set rel=maybe if it plausibly bears on one but the abstract is too thin to tell. Set rel=no otherwise.

Set dev=yes if the work is in embryos, larvae, fetuses, or developing/juvenile animals, or in cultured cells taken from them. Set dev=no for adult animals and adult humans.

HARD CASES - the project already knows these literatures drifted into the corpus by keyword accident. Mark them rel=no unless they genuinely report one of the six relationships:
- adult cat/rat motor-unit studies: axotomy, cross-reinnervation, spinal cord injury, EMG decomposition, strength training, fatigue, tremor
- vestibular compensation, labyrinthectomy, chick tangential nucleus or medial vestibular nucleus electrophysiology
- zebrafish optic flow, optomotor response, pretectum, prey capture circuit mapping
- growth-cone collapse assays that only describe cytoskeletal mechanism with no dose, angle or rate

In note, write at most 12 words: the measured input, the measured output, and the number if the abstract gives one. Example: "netrin dose -> turning angle, r=0.91". If rel=no, write the reason in 3 words.

## The fields

- "rel": one of "no", "maybe", "yes"
- "iface": one of "0", "1", "2", "3", "4", "5", "6"
- "grade": one of "none", "a", "b", "c", "d"
- "dev": one of "no", "yes"
- "note": text
- "quote": four to ten words in a row, copied from the item, on which the answer rests; null where it rests on something that the item leaves out
