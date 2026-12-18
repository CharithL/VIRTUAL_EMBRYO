# Can a virtual tadpole learn to build its own circuit?

**CHARITH research update · 17 December 2026**

[Original review](sources/CHARITH-Review.md) · [Uploaded tadpole paper](sources/journal.pcbi.1009654.pdf) · [Study index](Tadpole-Studies.csv)

**The strongest evidence for self-construction comes from the living tadpole’s visual system.** Visual experience influences progenitor fate, axon branching and dendritic geometry. In the swimming models, generated connectivity can drive motion and a simulated body can push against a restraint. I found no post-2021 *Xenopus* model that sends the resulting motion back through sensors and shows that this changes which anatomical connections form or survive.

For CHARITH, the decisive comparison is whether a developing circuit keeps different connections when it controls its own sensory input than when it receives exactly the same input as a recording.

## What the virtual tadpole can do

### The starting point in 2021

[Ferrario et al.](https://doi.org/10.1371/journal.pcbi.1009654) model a newly hatched *Xenopus laevis* at stage 37/38. Their central nervous system model has about 2,300 neurons in 12 supplied classes. In the anatomical version, axons grow across simplified sheets of tissue. Crossings with dendrites provide opportunities for probabilistic connections. Some pathways also require estimated connectivity. A statistical version can generate connections more directly.

A skin stimulus can start a competition between the two sides of the hindbrain. The winning side helps set the initial bend. Alternating motor spikes then drive muscles in a separate 3D body surrounded by simulated water. The paper also models stopping. The authors explicitly discuss the limited evidence for movement-dependent proprioception at this age. A skin stimulus at the start establishes sensory control of behavior. To demonstrate developmental feedback, the model would also have to sense the consequences of the behavior and let them affect the next round of growth.

### The 2025 follow-up added a physical obstacle

[Farjami et al., iScience](https://doi.org/10.1016/j.isci.2025.114068) asked how a tadpole escapes when gripped. They combined high-speed video, motor recordings and the virtual tadpole. Ordinary swimming sends fast contractions from head to tail. During struggling, longer bursts travel predominantly from tail toward head. The team reconstructed motor commands from the recordings and tested them against simulated forceps.

| Head compression as a fraction of head width | Outcome in the reported simulation |
| --- | --- |
| 11.8% | Escaped after one struggling contraction |
| 12.4% | Escaped after six struggling contractions |
| 13.0% | Remained caught |

These are individual model conditions from Figure 6 and its accompanying text. They are not measured escape probabilities. Water forces alone were insufficient to free the animal. Body contact with the gripping object provided additional force. Even reversing the order of ordinary swimming commands still produced forward motion. **The body can change what a motor command accomplishes.**

The [paper’s Video S4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12723385/) shows the escape in slow motion. In the public [tadpole-and-forceps code](https://github.com/a-palyanov/sibernetic-vt/tree/aa2bad99fbfa986dcddaa9062f380f5156c76623), the [fluid simulator](https://github.com/a-palyanov/sibernetic-vt/blob/aa2bad99fbfa986dcddaa9062f380f5156c76623/src/owPhysicsFluidSimulator.cpp#L130-L226) reads motor neuron positions and spike times from a file. This explains the boundary of the result. The simulated grip changes the movement, while the struggling commands used for this test come from the researchers. The model does not learn an escape circuit by trying to escape.

### What makes the swimming network work

- **Initiation and coordination.** In hatchlings, [Larbi et al., 2022](https://doi.org/10.3389/fncir.2022.1027831) found that disrupting midbrain pathways could change swim onset and direction while leaving sustained swimming possible. In developing larvae, [Bacqué-Cazenave et al., 2022](https://doi.org/10.1038/s41467-022-30636-6) showed how a copy of the swim command and signals from balance organs jointly affect eye movements. A motor command copy can predict a turn before the senses report its outcome.
- **Circuit assembly.** [Ferrario et al., 2023](https://doi.org/10.1523/JNEUROSCI.0520-22.2022) simulated axon growth and contacts in a spinal model with 1,382 neurons and roughly 90,000 synapses. Inhibitory neurons with higher input resistance normally received weaker inputs. With this relationship, the model generated reliable alternating activity at 15–19 Hz. After the authors randomized input strengths, 33 of 100 simulations sustained alternating rhythms, 47 became one-sided and 20 stopped early. Reversing the relationship caused all 100 trials to fail within four cycles. These are neural rhythms measured in simulations. The authors did not train the relationship through movement.
- **Short-term memory.** [Heitler et al., 2026](https://doi.org/10.1152/jn.00413.2025) showed how activity-dependent sodium pumps in a four-neuron model can reduce excitability after a swim and shorten a subsequent bout. This gives CHARITH a control for apparent learning caused by a temporary change in cell state. [Model files](https://doi.org/10.17630/d12e92c7-3f42-45df-85b3-3ee3f3067bac) require the proprietary Neurosim program.
- **Sensory pathways.** [Barrios et al., 2024](https://doi.org/10.3389/fneur.2024.1439784) found that responses to balance signals change as larvae develop. [Lavenu et al., November 2026](https://doi.org/10.1113/JP291318) showed in an isolated brainstem and spinal cord that local and cross-midline inhibition shape these responses. This supports testing a motion-sensing pathway in a model of the appropriate stage. It leaves open whether repeated motion rewires the pathway.

## Where experience changes developing anatomy

These experiments concern the optic tectum, a midbrain structure that receives retinal signals. The work spans different stages and different animals. Applying these findings to the hatchling spinal cord would be a new hypothesis.

| Study in living tadpoles | Observation | What CHARITH should track |
| --- | --- | --- |
| [Huang et al., PNAS, 2024](https://doi.org/10.1073/pnas.2316542121) | Darkness favored continued progenitor proliferation. Visual stimulation favored neuronal differentiation. The authors identified roles for BRCA1 and ELK-1 in this experience dependence. | Each progenitor’s descendants and the timing of differentiation |
| [Kutsarova et al., PLOS Biology, 2023](https://doi.org/10.1371/journal.pbio.3002070) | Imaging individual retinal axons showed more exploratory branching when their activity was out of sync with nearby inputs. Synchronous activity favored branch stability. Different parts of BDNF signaling contributed to these effects. | Branch births, losses and survival relative to nearby activity |
| [Zheng et al., Communications Biology, 2026](https://doi.org/10.1038/s42003-025-09507-5) | With longer daily light exposure, tectal neurons had longer, more highly branched dendritic trees and weaker excitatory synaptic responses. Synaptic responses and receptor expression could recover under the standard light cycle. | Morphology, excitability and synaptic strength measured separately |
| [Li et al., Developmental Neurobiology, 2026](https://doi.org/10.1002/dneu.70007) | As the visual map changed, dendritic growth kept pace with overall tissue growth and individual cells still responded to a broad visual region. | Branch dimensions normalized by tissue size, plus functional responses |

**Why this matters.** A neuron can grow more branches while its synapses weaken. A larger arbor alone cannot establish that the circuit acquired more functional connections. Count identifiable synapses and test their function independently. The [2026 review by Hayes et al.](https://doi.org/10.3389/fnbeh.2026.1806003) describes behavioral measures, including visual avoidance, for testing the consequences of circuit changes in later larvae.

## The closest tests of the missing links

**An experimental control worth borrowing.** [Kawashima et al., Neuron, 2025](https://doi.org/10.1016/j.neuron.2025.05.017) compared larval zebrafish swim commands paired with visual feedback, commands without feedback and passive visual replay. Spiking in the serotonin neurons they studied rose after a swim paired with feedback. Either component alone failed to produce that rise. The study measures neural responses and motor learning. Whether those responses change anatomical wiring over development remains open.

**Four computational precedents address different steps.**

| Study | Demonstrated capability | Boundary |
| --- | --- | --- |
| [Liu et al., 2025, simZFish](https://doi.org/10.1126/scirobotics.adv4408) | A virtual fish uses apparent visual motion to hold position in a current. | The researchers supplied and revised the circuit architecture. |
| [Kirchner et al., 2025](https://doi.org/10.7554/eLife.87527) · [MATLAB code](https://github.com/comp-neural-circuits/dendritic-growth) | Dendrites grow toward potential synaptic sites. Correlated activity affects contact survival, which affects branch retention. | Presynaptic activity groups are assigned. There is no swimming body. |
| [Plantec et al., ALIFE 2024](https://arxiv.org/html/2406.09787v1) · [LNDP code](https://github.com/erwanplantec/LNDP) | An artificial agent can add and prune edges during interaction. In the foraging task, connections shifted toward the newly rewarded action after the food location changed. | The number of nodes is fixed and the model uses reward. Graph edges have no physical axon trajectories. |
| [Realmuto et al., November 2026 preprint](https://arxiv.org/abs/2611.23441) · [release v0.1.0](https://github.com/jonreal/deep-spine/blob/v0.1.0/REPRODUCING.md) | Spontaneous motor drive moves a two-joint limb. Feedback from six muscles shapes reflex strengths through Hebbian learning. | The [reflex layer](https://github.com/jonreal/deep-spine/blob/v0.1.0/deep_spine/spine/ia_reflex.py#L37-L38) initializes a matrix and the [learner](https://github.com/jonreal/deep-spine/blob/v0.1.0/deep_spine/hebbian/hebbian_learner.py#L87-L110) changes its values. A small weight is not evidence of axonal retraction. |

Two code checks clarify what counts as a structural event. In the dendrite model, [the main loop](https://github.com/comp-neural-circuits/dendritic-growth/blob/05ad7796a785566ee9863f6b4e97cb1be64bb0fb/DenGrowth_2D_fixed.m#L135-L255) calls distinct growth, retraction and pruning functions. In the artificial agent, [the update rule](https://github.com/erwanplantec/LNDP/blob/c66e6a9b5fd0961264e078be5db104bbbdd3a483/lndp.py#L298-L331) edits the matrix that specifies which edges exist. The former tracks physical geometry and the latter tracks graph connectivity.

## First CHARITH test

Start with a small virtual swimmer and a developing visual circuit. This choice keeps the proposed growth rules close to the tadpole experiments. The sensory input is the movement of the scene across the eyes as the body turns. The circuit can alter the next turn. Use a fixed initial set of neurons for the first comparison to isolate contact survival. A later experiment can separately allow feedback to change progenitor differentiation.

1. **Pair the runs.** Give matched copies the same starting cells, candidate contacts and world. The live swimmer controls the scene it sees. A second swimmer receives the live swimmer’s recorded visual stream. Introduce small independent motor disturbances in both runs and check that the replay swimmer’s actions no longer control the displayed motion. Add a disconnected condition.
2. **Separate mechanisms.** Repeat each condition with either contact formation and removal enabled or only synaptic weights adjustable. Match initial connectivity, spontaneous drive and exposure duration. Record contacts using persistent identifiers, birth times and loss times.
3. **Test anatomy and behavior.** Compare survival of initially matched contacts and the identity of later targets. Freeze all plasticity, let temporary post-swim effects subside, then restore live sensing for every group. Test avoidance of unfamiliar moving objects under identical conditions. Report differences across paired random seeds with uncertainty.
4. **Interpret conservatively.** A live–replay difference in contact survival would support an effect of control over sensation on wiring. Better avoidance alone could come from weight changes. To test whether the new wiring contributes to behavior, compare the live–replay advantage with and without structural changes enabled. Matching live and replay results would weaken the claim that control over sensation matters under these conditions.

## Scope and verification

This targeted follow-up covers studies found after the December 2021 baseline through 17 December 2026. Searches combined *Xenopus*, virtual tadpole, Sibernetic, swimming, struggling, postural feedback, visual experience, progenitor fate, retinal axons, structural plasticity and replay. The [study index](Tadpole-Studies.csv) distinguishes animal experiments, simulations, the review and the preprint. The [original 96-query record](sources/CHARITH-Search.md) and [26-row table](sources/CHARITH-Evidence.csv) are unchanged.

The numerical results above come from the cited authors. Source checks were static. No simulation, reproduction or new CHARITH experiment was run. The search does not establish that a complete model is impossible or absent from all literature.
