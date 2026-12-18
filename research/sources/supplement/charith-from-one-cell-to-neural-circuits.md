# From One Cell to Neural Circuits: A Reproducible Review of Computational Models of Embryonic and Neural Development

## Executive Verdict

No single executable model identified in this review carries a fertilized cell continuously through to a functioning nervous system. The furthest biologically validated continuous transition from one cell is a mouse model that runs from the zygote to a late blastocyst of roughly 128 cells, coupling gene-regulatory ordinary differential equations to subcellular-element mechanics and validating the outcome against imaging and single-cell transcriptomic data ([Cang et al., PLOS Computational Biology](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571)). Everything beyond that point is modelled by separate, stage-specific programs that begin from an imposed anatomy rather than inheriting the previous stage's cells, lineage and physical state.

Functional neural development is demonstrated only in fragments. Spinal locomotor circuits that drive coiling and swimming are built and compared with zebrafish physiology, but without sensory feedback ([Roussel et al., eLife](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)). Activity-dependent synaptic and dendritic organization is reproduced at the single-neuron scale ([Kirchner et al., eLife](https://elifesciences.org/articles/87527)). A late-gestation fetal brain-body model closes a sensorimotor loop through spike-timing-dependent plasticity and shows that intrauterine versus extrauterine sensory experience changes simulated cortical multisensory responses ([Embodied Brain Model, Scientific Reports](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)). Spontaneous network activity is modelled mechanistically in embryonic chick spinal cord ([J Neurosci](https://www.jneurosci.org/content/25/14/3601)). None of these share state with an embryonic model that began at fertilization.

The strongest causal evidence encountered in this review that changing a cell's experience changes the embryo comes from early patterning, not from the nervous system. A rule-based blastocyst model predicted that delaying ERK activation by 24 hours would reduce primitive endoderm specification, and that prediction was tested experimentally ([PLOS Biology](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)). Neural-tube models predict that gene knockouts change closure probability and defect type, but those comparisons are retrospective against known mouse phenotypes rather than prospective experimental tests ([Berkhout et al., Current Research in Toxicology](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)). The chain from a changed cellular input to a changed circuit and then to changed behaviour has not been demonstrated end to end in one executable system.

A recent multiscale review reaches the same structural conclusion: no single framework captures the full complexity of morphogenesis, the frameworks address different scales and are not interchangeable, and most current models capture only parts of the developmental continuum ([npj Systems Biology and Applications](https://pmc.ncbi.nlm.nih.gov/articles/PMC13675182/)). The practical implication for CHARITH is that an integrated architecture is not a matter of scaling one existing simulator. It requires a coupling layer that passes physical and molecular state across models that were each built to stand alone.

The plain-language answer, stated fully at the end, is this: today's software can demonstrably predict local, stage-specific consequences of a changed cellular or synaptic input, and in a few cases those predictions have been experimentally confirmed. It cannot yet predict, from a change in what a developing cell or neuron experiences, the whole embryo or the functioning nervous system that will result.

## Scope, Search Strategy and Evidence Standards

### Search and coverage

Searches were run on 17 December 2026. They targeted scholarly indexes and publisher sites, and returned records from PubMed and PubMed Central, PLOS, Nature Portfolio, eLife, Europe PMC, bioRxiv, arXiv, Cell Press, and project and repository pages. Representative queries included `embryogenesis mechanochemical feedback cell-based model`, `neurulation apical constriction computational model`, `developmental axon guidance activity dependent synaptogenesis simulation`, `embryonic spinal spontaneous activity neuromuscular model`, `fetal movement sensory reafference closed loop plasticity`, `whole embryo morphogenesis multiscale model review`, `human embryo spatial transcriptome atlas`, and repository- and author-specific queries for the lead papers named in the brief. Lead papers were verified independently rather than accepted from the brief.

Coverage spans foundational pre-2021 work where it remains the reference implementation, with priority given to work since 2021. Access limitations matter: several primary papers are paywalled at the publisher, so evidence was taken from PubMed Central or Europe PMC versions and from abstracts where the full text was unavailable. No model source code was executed for this review, for reasons set out below.

### Inclusion criteria

A work was included as an executable model if it reported a simulation with defined state variables and at least one developmental or neural mechanism, and if its methods or results described the stage it actually reached. Atlases, lineage reconstructions and trajectory-inference tools were included separately as reference data and inference resources, not as mechanisms. Engines were included when their published use demonstrated a capability relevant to development.

### How claims are graded

Three distinctions are used throughout. A property is *demonstrated dynamically* when it arises from the model's own state updates and is compared with observation. It is *imposed* when the modeller prescribes the behaviour, geometry, timing or rule that produces the outcome. It is *missing* when the model does not represent it at all. These grades follow what the reviewed text supports, not what an engine could in principle do. This distinction is the difference between an engine's possible features and the capabilities enabled in a published experiment.

### What was and was not executed

The strongest accessible examples were not run. The reasons are concrete: the leading continuous model is a custom C++ subcellular-element code with transcriptomic inputs and multi-hour tissue-scale runs; the neural-tube model depends on a CompuCell3D installation and a configured gene-regulatory network; the fetal brain-body model contains millions of neurons and billions of synapses; and several papers do not publish runnable code or model files. Reproduction status is therefore recorded as not attempted for every implementation, with the prerequisite for a genuine reproduction noted. This is a limitation of the review, not evidence about reproducibility. Claims about runtime and compute below are the authors' reported figures, not independent measurements.

## The Central Finding: Continuity Is the Missing Axis

The decisive gap is not any single mechanism. It is continuity. Models cluster at two ends of development, and almost nothing spans the middle. At the early end, a small number of models begin at or near the zygote and stop at the blastocyst or implantation. At the neural end, models begin from an imposed spinal cord, cortical sheet or fetal body and simulate circuit activity, movement or learning. Between them, gastrulation, neural induction and neural-tube formation are modelled as isolated events with prescribed starting geometry.

Figure 1 makes the pattern explicit. Each bar marks the developmental window a model actually demonstrates, not what its engine could theoretically support.

![Figure 1. How far each executable model reaches along development](./charith_figs/reach.png)

Three consequences follow. First, the only bar that begins at the zygote ends at the blastocyst. Second, no bar crosses from gastrulation into neural function. Third, the neural and sensorimotor models on the right all begin from anatomy that another model, or a human modeller, had to supply. The developmental continuity test, applied later, fails at every junction between these bars.

## Deep Review of the Strongest Executable Models

### Cang et al. 2021: zygote to late blastocyst

This is the reference point for continuous development from one cell. The model represents a mouse embryo in three dimensions at subcellular resolution, couples ordinary differential equations for gene regulation to a subcellular-element method for mechanics, and runs from a single zygote to a late blastocyst at the 128-cell stage ([Cang et al., PLOS Computational Biology](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571)). It models Oct4/Cdx2 regulation of trophectoderm versus inner cell mass, Nanog/Gata6 regulation of epiblast versus primitive endoderm, Fgf4/Fgfr2 signalling, selective cell adhesion informed by EphA4/EphrinB2, cell division, movement, zona pellucida confinement and cavity formation.

Its power comes from combining fate specification with mechanics in one run. Its limits are equally instructive. The embryo is placed in a spherical geometry. Divisions are synchronous through the 32-cell stage, after which cell-cycle times are drawn randomly from a uniform window. Because the transcriptomic data lacked trophectoderm, the model assumes stronger adhesion between trophectoderm and epiblast than between trophectoderm and primitive endoderm. The reported mechanism, that selective adhesion associated with EphA4/EphrinB2 plus attenuation of Fgf signalling yields robust epiblast/primitive-endoderm patterning, is a model-based finding rather than proof of the sole biological cause ([Cang et al.](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571)).

Code is available at the authors' repository, and the single-cell data are deposited under GEO accession GSE100597 ([Cang et al.](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571)). The article is open access under a Creative Commons Attribution licence; a separate software licence is not specified in the reviewed text.

### Four simple rules: blastocyst self-organization

A complementary mouse model shows how little can be sufficient. Four rules, acquire polarity on the surface, make inner-cell-mass fate choices from local FGF-related signalling, reduce adhesion on primitive-endoderm specification, and undergo apoptosis in the relevant positions, generate blastocyst-like organisation including trophectoderm and inner-cell-mass patterning, cavity formation, and epiblast/primitive-endoderm segregation ([PLOS Biology](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)). The model was run in two and three dimensions and reproduces selected mutant and experimental phenotypes.

Its scientific value is causal. The model predicted that the duration or timing of FGF/ERK competence affects lineage proportions, specifically that delaying ERK activation by 24 hours reduces primitive-endoderm specification, and the authors report experimental confirmation of that prediction ([PLOS Biology](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)). This is one of the few cases identified in this review where a developmental simulation generated a testable prediction that was then tested.

The limits are the mirror image. The model targets patterning, not developmental timing. Polarity and outer-cell identity are assigned by a simplified neighbour-count rule rather than established biologically, and the work addresses the early blastocyst only ([PLOS Biology](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)). It does not begin at a single cell in the reviewed description and does not model neural development.

### MG#: implantation mechanics

MG# is a three-dimensional agent-based deformable-cell model of mouse implantation-associated morphogenesis, roughly the E4.5 to E5.5 blastocyst-to-egg-cylinder transition. Each cell has triangulated membrane particles and an intracellular particle, and overdamped mechanical interactions generate motion. It is implemented in C# and reports about four minutes per simulation on an Intel Core i7-6600 with 16 GB of RAM ([MG# model, PLOS One](https://pmc.ncbi.nlm.nih.gov/articles/PMC8318228/)).

The model shows trophectoderm elongation followed by apical constriction and invagination, epiblast lumenogenesis, flattening into a cup-like shape, and displacement toward the uterine side. Critically, the key behaviours are prescribed: trophectoderm events are imposed by changing spring equilibrium lengths and apical radii, and lumenogenesis is triggered by breaking apical adhesive links and applying repulsion. Cell divisions are omitted, and the model represents only epiblast and trophectoderm, omitting primitive endoderm, uterine tissue and gene regulation ([MG# model](https://pmc.ncbi.nlm.nih.gov/articles/PMC8318228/)).

Its causal evidence is mechanical and clean. Removing trophectoderm-epiblast mechanical contacts allows the epiblast to return toward its original shape, which supports a mechanical explanation for epiblast shaping and positioning. Source code and a Unity viewer are published ([MG# core](https://github.com/guijoe/MGSharpCore)). A software licence is not specified in the reviewed text.

### SimuCell3D: a three-dimensional tissue-mechanics engine

SimuCell3D is not a developmental model but the most capable open-source chassis for one. Each cell membrane is a closed triangulated surface whose shape changes under volume, area, cortical-tension, bending, adhesion and repulsion forces, with local remeshing for large deformations. It handles growth, cytokinesis, cell removal, nuclei, lumens and extracellular matrix, and can import segmented microscopy geometries ([SimuCell3D, Nature Computational Science](https://www.nature.com/articles/s43588-024-00620-9)).

Its benchmarks are strong. A tissue grew to 125,000 cells in one day on an Intel Xeon W-2245 using 16 threads, and the node-coupling contact model reproduced the Young-Dupré relationship in cell doublets and triplets ([SimuCell3D](https://www.nature.com/articles/s43588-024-00620-9)). A demonstration found that increased cortical tension, rather than a two-order-of-magnitude increase in adhesion strength, was sufficient to disrupt a monolayer vesicle.

The limitation is exactly the one that matters for CHARITH. The published biological applications are particular setups, some with static boundaries or without growth and division, and none establishes developmental patterning or fate specification ([SimuCell3D](https://www.nature.com/articles/s43588-024-00620-9)). SimuCell3D provides the mechanical substrate on which a developmental control layer could act; it does not supply that layer.

### sEMTor: epithelial-mesenchymal transition and delamination

sEMTor is a two-dimensional agent-based model of a proliferating pseudostratified neuroepithelium, derived from an earlier model and applied to chick tissue and neural-crest-like EMT. Each cell is a nucleus connected to apical and basal points by dynamic springs representing viscoelasticity, adhesion, cell-matrix attachment and apicobasal straightness ([Nature Communications](https://www.nature.com/articles/s41467-024-51372-z)).

The model compares combinations and timings of EMT-like events, including loss of apical adhesion, loss of basal attachment, protrusive activity, relaxation of apicobasal straightness and interkinetic nuclear movement. It reports that basal nuclear positioning and protrusive activity strongly influence the timing and direction of extrusion, while many event orders have marginal effects ([Nature Communications](https://www.nature.com/articles/s41467-024-51372-z)). A stand-alone web simulator is available ([sEMTor](https://semtor.github.io/)).

The abstraction is substantial. The matrix is a straight, non-deformable line, cells experience no confinement, nuclear shape changes are not modelled, and the EMT steps are independently controllable mechanical events rather than molecular gene-regulatory mechanisms. The demonstrated endpoint is extrusion, not subsequent migration or differentiation ([Nature Communications](https://www.nature.com/articles/s41467-024-51372-z)).

### Gastruloid symmetry breaking

A three-dimensional coarse-grained agent-based model addresses how an initially near-symmetric aggregate breaks symmetry and forms an axis. Cells are point agents in an overdamped medium with short-range adhesion or surface-tension forces and optional long-range chemotaxis-like forces, coupled in a later version to a minimal genetic-mechanical network ([Hormoz laboratory, bioRxiv](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621816/)). The simulations start from a near-spherical aggregate of 1,500 cells, with 25 percent assigned as peripheral and the rest as core, and a radial prepattern.

The headline result is mechanistic: adhesion alone generally produced weak or unstable asymmetry, while adding long-range attraction among peripheral cells broadened the parameter region producing a high-asymmetry, single-axis outcome, and in the top one percent of simulations by asymmetry, 99.94 percent included outer-outer long-range attraction ([Hormoz laboratory](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621816/)). Human embryonic stem-cell gastruloids treated with the Wnt agonist CHIR99021 elongated reproducibly and showed adjacent TBXT, SOX2 and SOX17 domains by 72 hours, providing experimental context.

The caveats are decisive for ranking. The work is a bioRxiv preprint and has not been peer reviewed. The model is phenomenological and coarse-grained, the initial mechanical model prespecifies radial cell types, and the regulatory network is a designed minimal circuit rather than a demonstrated biological one. It does not start from a single cell and does not reach neural function ([Hormoz laboratory](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621816/)).

### Berkhout et al.: neural tube closure

This is the strongest mechanistic model of neurulation reviewed. It is a multicellular agent-based model in CompuCell3D using a Cellular Potts framework, configured to be human-like in geometry, timing and spatial organisation, and representing a two-dimensional dorsoventral section of the mid-lumbar region with a thickness of one micrometre. It begins from a planar neural plate of 252 by 50 micrometres, approximating human gestational day 28 or Carnegie Stage 10, and runs six stages over about 50 simulated hours to a closed neural tube with delaminated neural crest cells ([Berkhout et al., Current Research in Toxicology](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)).

It embeds a cell-level gene regulatory network and tissue mechanics covering floor-plate formation, median and dorsolateral hinge points, apical constriction, neural-fold elevation and fusion, and neural crest delamination, with SHH, BMP4, FGF8, ATRA, WNT, NOG and associated regulators. Perturbations are represented as gene knockouts or hyperactivation, with each scenario simulated 20 times, and predictions are compared with reported mouse phenotypes ([Berkhout et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)).

The simplifications are significant and explicitly stated: the segmentation clock is abstracted without its regulators, inward movement of surface ectoderm is approximated by a directional vector force, E- to N-cadherin switching is collapsed to a single variable, and a neural canal reduction of at least 50 percent is defined as a defect. The model is a two-dimensional section, not a whole embryo, and the comparisons are retrospective rather than prospective or experimental ([Berkhout et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)). The article is open access under CC BY 4.0; model code availability is not specified in the reviewed text.

### Neurulation vertex models: apical constriction and calcium feedback

A mechanochemical vertex model simulates the apical-constriction phase of neural tube closure in Xenopus, beginning from a hexagonal lattice of 271 neural-plate cells and 60 virtual surface-ectoderm cells. Calcium flashes drive actomyosin-dependent changes in cell-edge line tension and ratchet-like reductions in cell area and perimeter, and the anterior neural-plate area falls to roughly two to eight percent of its initial area over the 40-to-60-minute constriction period ([bioRxiv](https://www.biorxiv.org/content/10.1101/2024.12.31.630855v1.full)).

The most relevant feature is a two-way variant that adds stretch-sensitive calcium channels, so mechanical deformation can affect calcium signalling and the flash profiles become outputs rather than inputs. This is a genuine mechanochemical feedback loop, albeit in two dimensions and restricted to apical constriction ([bioRxiv](https://www.biorxiv.org/content/10.1101/2024.12.31.630855v1.full)). The one-way model prescribes calcium profiles from experiment; the two-way model tests whether feedback is sufficient. Simulations use CelluLink, described as an open-source Python package. The model does not demonstrate neural-tube fusion, neural differentiation, or function.

### Roussel et al.: spinal locomotor circuits to movement

This is the most complete circuit-to-behaviour model in the review. It builds spinal locomotor circuits for developing zebrafish using Izhikevich-style membrane equations, with single-compartment neurons arranged in simplified rostrocaudal chains on both sides of the body and coupled to a simplified musculoskeletal model. It models single coiling after 17 hours post-fertilization, double coiling around 24 hours, and swimming including burst and beat-and-glide swimming ([Roussel et al., eLife](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)).

The model proposes a transition from pacemaker-based rhythm generation during coiling, driven by recurrently connected ipsilateral caudal pacemaker neurons and electrically coupled spinal neurons, to network-based rhythm generation during swimming. It reproduces coiling frequency and duration, periodic depolarizations, synaptic bursts and neuronal phase relationships, and was tested by silencing populations and changing synaptic parameters ([Roussel et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)).

The critical gap is sensory. Motoneuron activity drives muscle output and body bending, but the reviewed description contains no proprioceptive or tactile feedback closing the loop from movement back to the circuit. Several connections and cell identities are explicitly hypotheses, including electrical coupling between motoneurons and V0d neurons and the assignment of V0d as the commissural inhibitory population in coiling. The neurons and musculoskeletal system are simplified, and the model covers selected locomotor behaviours rather than the full repertoire ([Roussel et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)).

### Embryonic spinal spontaneous activity

A three-variable mean-field model of the embryonic chick spinal cord explains episodic spontaneous activity through activity-dependent intracellular chloride dynamics. The variables represent mean membrane potential, fast synaptic depression, and intracellular chloride concentration, with recurrent chloride-mediated synaptic excitation, chloride efflux during episodes, NKCC1-mediated recovery between episodes, and faster synaptic depression producing within-episode cycling ([J Neurosci](https://www.jneurosci.org/content/25/14/3601)).

The model was compared with electrophysiological recordings from isolated E9 to E11 spinal cords, and predictions for episode interval and duration agreed when synaptic conductance or chloride handling was altered ([J Neurosci](https://www.jneurosci.org/content/25/14/3601)). It is an idealized population-average model, not a cell-by-cell network, and it does not simulate developmental progression. Its importance for CHARITH is that it supplies a mechanism by which a developing network can generate structured activity before sensory input, using only its own ion dynamics and synaptic depression.

### Kirchner et al.: activity-dependent synaptogenesis

This model addresses how dendritic arbors and synapses organize from a combination of activity-independent cues and local activity-dependent plasticity. Several neuronal somata and potential synaptic sites are distributed in a flat cortical sheet; potential synapses release diffusive attractant-like growth signals that guide branch extension; formed synapses undergo local plasticity in which coincident pre- and postsynaptic activity potentiates them while local postsynaptic activity without presynaptic input depresses them; synapses below a threshold are removed and branches retract toward stable synapses ([Kirchner et al., eLife](https://elifesciences.org/articles/87527)).

The model produces synaptic overshoot, pruning and stabilization, with a stabilized Sholl profile that qualitatively matches reported developing mouse medial prefrontal cortex and hippocampal data, and dendritic wiring close to optimal length. Stable, input-selective arbors with spatially organized synapses are shown at 72 hours, with continued stability reported through 144 hours in a supplement ([Kirchner et al.](https://elifesciences.org/articles/87527)).

This is the clearest demonstration in the review that the consequences of activity can shape structure, and that the resulting structure can be selective for correlated input. It remains a two-dimensional single-neuron-scale model with assigned activity groups, not a circuit or an organism.

### Embodied Brain Model of the Human Foetus

This is the only reviewed model that closes a sensorimotor loop through a body and environment and then measures a change in cortical organisation. It represents a fetus at 32 weeks of gestation with a musculoskeletal body of 21 rigid parts, 20 joints, 36 degrees of freedom, 390 muscles, proprioceptive receptors, 3,000 tactile receptor models and head-mounted vision, interacting with a uterine membrane and amniotic fluid. Spinal oscillators, alpha and gamma motor neurons and sensory interneurons connect to a cortical network of 2.6 million leaky integrate-and-fire neurons and 5.3 billion synapses, with learning by spike-timing-dependent plasticity ([Embodied Brain Model, Scientific Reports](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)).

After 1,000 seconds of simulated learning, the model shows cortical responses selective for body-part somatosensory inputs. In a later test using a 40-week body model, cortical models trained in the intrauterine condition showed more regions responding to simultaneous visual and somatosensory input than models trained in the extrauterine condition ([Embodied Brain Model](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)). This is a controlled comparison of two environments, and it is the strongest available demonstration that a change in what a developing nervous system experiences changes its simulated organisation.

The limits are stage and scope. The model begins at 32 weeks, does not simulate cell birth, differentiation, migration or continuous anatomical development, and its comparisons support selected movement and activity properties rather than experimentally validating the learning result in human fetuses ([Embodied Brain Model](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)). It is a powerful end-state model, not a developmental trajectory.

### EMFANT and MIMo: fetal and infant sensorimotor platforms

EMFANT is a MuJoCo-based human fetal and infant platform with a 45-part body, 15 joints, 31 degrees of freedom when coupling is applied, 186 muscles, muscle force-length and force-velocity behaviour, tendon elasticity, 1,000 tactile sensors with a Merkel-cell low-pass response, and a soft uterine approximation. Neural components include alpha and gamma motor neurons, spindle Ia and tendon Ib feedback, a Bonhoeffer-van der Pol oscillator and signal delays, with an optional large-scale cortical model ([EMFANT, University of Tokyo](https://www.isi.imi.i.u-tokyo.ac.jp/public/emfant/)).

Its uterine model is based on MRI at 34.5 weeks of amenorrhea, and the page states that source code and model assets are being prepared for public release. No quantitative validation results or comparison metrics are provided, and the platform does not model development from a cell ([EMFANT](https://www.isi.imi.i.u-tokyo.ac.jp/public/emfant/)).

MIMo is an open-source MuJoCo infant model based on an average 18-month-old, with binocular vision, proprioception, vestibular sensing and point-based touch, used to study learned reaching, standing, touching and catching. It has 82 body degrees of freedom plus six eye degrees of freedom, and code is available at the authors' repository ([MIMo, arXiv](https://arxiv.org/html/2312.04318v1)). It contains no brain or neurons and does not model biological maturation; its demonstrated behaviours are explicitly not presented as faithful accounts of infant learning.

### EmbryoMaker and BETSE: general frameworks

EmbryoMaker is a customizable framework in which users design gene networks that regulate cell signalling and behaviours including division, adhesion, polarisation, apoptosis, contraction, and extracellular-matrix and signal secretion, with an editor for initial conditions, mutations and experimental manipulations ([EmbryoMaker, Bioinformatics](https://europepmc.org/article/MED/26342230)). It is genuinely general and explicitly supports epithelia, mesenchyme and their interactions, but the reviewed abstract does not establish that any simulation begins at a single cell or reaches a functioning nervous system, and it gives no quantitative validation.

BETSE is a finite-volume bioelectric tissue simulator that tracks ion concentrations, fluxes, charge, voltage and current on a Voronoi cell grid, including pumps, channels, gap junctions and extracellular transport. It reproduced experimental membrane permeability, ion concentration and resting-potential measurements, and realistic transepithelial potentials and wound signals ([Pietak and Levin, PLoS One](https://pmc.ncbi.nlm.nih.gov/articles/PMC4933718/)). Its practical scale was about 10,000 cells using roughly 14 GB of RAM with all features enabled. It models bioelectric physiology, not anatomical development or neural differentiation.

### Atlases and inferred trajectories are not mechanisms

A cluster of resources provides observations and inferred trajectories rather than executable mechanisms, and they should be used as calibration and comparison data. The Virtual Embryo project describes an open, AI-native atlas and knowledge graph focused on mouse, with a predictive virtual embryo as a stated long-term goal rather than a demonstrated simulator; the reviewed page reports no simulated starting state, endpoint or validation ([Virtual Embryo](https://virtualembryo.ai/about)). Its human stage browser presents a Carnegie-stage timeline from CS1 to CS23 and fetal stages to PCW20, drawing on the Human Developmental Biology Resource for thumbnails ([Virtual Embryo stages](https://virtualembryo.ai/stages?species=human&stage=PCW10)).

HOSTA provides single-cell and spatial transcriptomic data for human embryos at Carnegie stages 7 to 13, with an integrated lineage reconstruction spanning CS2 to CS13, and reports neural ectoderm, neural progenitors and developing brain, hindbrain and spinal-cord-related cells ([HOSTA, Nature Cell Biology](https://www.nature.com/articles/s41556-026-02128-y)). Its trajectories and ligand-receptor interactions are inferred, not tested causally, and sequencing access is controlled.

HESTA provides Stereo-seq spatial transcriptomics for 13 human embryos across Carnegie stages 12 to 23, with 77 sections and a proof-of-concept three-dimensional reconstruction from eight consecutive sections of a CS12 to CS13 embryo ([HESTA](https://db.cngb.org/hesta/help/)). The HDBR Atlas provides high-resolution histology, embryo imaging, fetal anatomy and gene expression for human embryos and fetuses ([HDBR Atlas](https://hdbratlas.org/about.html)).

Navigo is a generative model that learns a developmental vector field from a mouse embryogenesis atlas of 43 time points and 12.4 million cells, combining flow matching with RNA kinetics, and reports zero-shot perturbation prediction validated against independent in vivo data from six knockout genotypes ([Navigo, bioRxiv](https://www.biorxiv.org/content/10.64898/2026.06.18.733286v1)). It predicts cell-state trajectories and fate, not anatomy, mechanics or neural function.

A three-dimensional reconstruction of a single Carnegie stage 8 human gastrulating embryo used Stereo-seq across 62 sections and 38,562 spots to map 13 major clusters and five mesoderm subtypes, with computationally predicted FGF, IGF, BMP and WNT signalling ([Cell](https://www.cell.com/cell/fulltext/S0092-8674(24)00357-X)). It is a spatial snapshot of one embryo, not a time-resolved simulation. A review of C. elegans embryogenesis reports automated lineage tracking to roughly the 550-cell stage and membrane-based morphology reconstruction from 4 to 350 cells, limited by the onset of muscle twitching, and is explicit that it reviews resources rather than presenting an end-to-end simulation ([C. elegans review, Computational and Structural Biotechnology Journal](https://pmc.ncbi.nlm.nih.gov/articles/PMC9562942/)).

## Tracing Feedback Through the Code

### Four sources of change

The brief asks for change to be separated into four sources. The reviewed models map onto them unevenly. *Inside the cell*, gene-regulatory dynamics, cell-cycle state and spontaneous electrical activity are modelled in Cang, Berkhout, the four-rule model, the chick spinal model and Kirchner. *Between cells*, secreted signals, contact, mechanical stress and tissue geometry are modelled in Cang, MG#, SimuCell3D, sEMTor, the gastruloid model, Berkhout and the neurulation vertex model. *Outside the embryo*, maternal or extraembryonic signals and uterine mechanics appear only in MG# and, at late gestation, EMFANT and the fetal brain-body model; oxygen, nutrients, waste and temperature are not modelled in any reviewed developmental simulation. *Generated by movement*, muscle contraction, deformation, contact and receptor activity appear only in Roussel, the fetal brain-body model, EMFANT and MIMo, and only the fetal brain-body model closes the loop back to a learning neural network.

### Worked trace 1: FGF4/ERK to lineage sorting in the blastocyst

In Cang et al., the chain begins with Fgf4 secreted by cells and sensed through Fgfr2, which feeds the gene-regulatory network governing Nanog and Gata6. The network state biases a cell toward epiblast or primitive endoderm, and the fate change alters the cell's adhesion properties, which in turn changes how cells sort within the aggregate. Sorting changes the local signalling environment that neighbouring cells experience ([Cang et al., PLOS Computational Biology](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571)). The quantities split cleanly: gene expression and secretion are calculated dynamically from the ODEs; adhesion strengths are informed by transcriptomic data but the rule linking them to sorting is imposed; the spherical geometry and synchronous early divisions are imposed; and the prediction that Fgf signalling must be attenuated before the late 128-cell stage for proper organisation is a model result.

### Worked trace 2: morphogen network to neural tube closure

In Berkhout et al., SHH, BMP4, FGF8, ATRA, WNT and NOG fields feed a cell-embedded gene regulatory network. The network sets cell mechanical properties, including apical constriction, which changes hinge-point formation and fold elevation, which changes tissue geometry and closure ([Berkhout et al., Current Research in Toxicology](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)). Morphogen concentrations and network state are calculated dynamically; the tissue is a two-dimensional section; the segmentation clock is abstracted; surface-ectoderm movement is imposed as a vector force; and cadherin switching is collapsed to one variable. The causal claim, that a gene knockout or hyperactivation changes closure probability and defect type, is generated by the model and compared retrospectively with mouse phenotypes.

### Worked trace 3: activity to synaptic stabilization

In Kirchner et al., a potential synapse releases a diffusive attractant-like signal that guides a dendritic branch toward it. Contact forms a synapse. Correlated pre- and postsynaptic activity potentiates the synapse, while local postsynaptic activity without presynaptic input depresses it, and synapses below threshold are removed. Branch retraction toward stable synapses then reshapes the arbor, which changes which inputs a dendrite can sample, which changes future activity correlations ([Kirchner et al., eLife](https://elifesciences.org/articles/87527)). Growth signals and plasticity rules are imposed; synapse survival and arbor geometry are calculated dynamically; the match to mouse Sholl profiles is a qualitative comparison.

### Worked trace 4: movement to cortical selectivity

In the fetal brain-body model, random motor-neuron input initiates movement, muscles contract, and body deformation activates proprioceptive and tactile receptors. Those signals travel through spinal interneurons to cortex, where spike-timing-dependent plasticity changes synaptic weights, which changes the cortex's selectivity for body-part inputs ([Embodied Brain Model, Scientific Reports](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)). Body mechanics, receptor activation and cortical learning are calculated dynamically; the 32-week anatomy is imposed; and the comparison between intrauterine and extrauterine training is a simulation result rather than a human experimental finding.

## Three Tests of Developmental Realism

### Test 1: developmental continuity

Continuity fails almost everywhere. Cang et al. is the clearest pass at the early end: the same cells, lineage and physical state persist from zygote to blastocyst, with no stage reset, though divisions are synchronised early and geometry is imposed ([Cang et al.](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571)). The four-rule model begins at cleavage or compaction rather than at a single cell and therefore does not test the first transition ([PLOS Biology](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)).

Every later model begins from an injected state. MG# starts from a pre-constructed blastocyst geometry and omits divisions ([MG# model](https://pmc.ncbi.nlm.nih.gov/articles/PMC8318228/)). sEMTor starts from a steady-state epithelium after six hours of simulated equilibration ([Nature Communications](https://www.nature.com/articles/s41467-024-51372-z)). The gastruloid model starts from 1,500 cells ([Hormoz laboratory](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621816/)). Berkhout starts from a planar neural plate at day 28 ([Berkhout et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)). Roussel's successive coiling and swimming models are separately constructed rather than inherited ([Roussel et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)). The fetal brain-body model starts at 32 weeks ([Embodied Brain Model](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)). EMFANT starts at 34.5 weeks ([EMFANT](https://www.isi.imi.i.u-tokyo.ac.jp/public/emfant/)). Each junction between bars in Figure 1 is a reset.

### Test 2: causal response

Causal response is better supported than continuity, but unevenly. The strongest evidence is the four-rule blastocyst prediction that delaying ERK activation reduces primitive endoderm, which was experimentally tested ([PLOS Biology](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)). Cang et al. reports that adhesion onset timing is relatively robust while Fgf signalling must be attenuated before the late 128-cell stage, a model-derived sensitivity result ([Cang et al.](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571)).

Mechanical causal responses are demonstrated within models. Removing trophectoderm-epiblast contacts changes epiblast shape in MG# ([MG# model](https://pmc.ncbi.nlm.nih.gov/articles/PMC8318228/)). Increasing cortical tension disrupts a monolayer vesicle in SimuCell3D while a large adhesion increase does not ([SimuCell3D](https://www.nature.com/articles/s43588-024-00620-9)). Adding long-range attraction among peripheral cells converts weak, unstable asymmetry into robust single-axis formation in the gastruloid model ([Hormoz laboratory](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621816/)). Changing calcium flash profiles or enabling stretch-sensitive channels changes apical constriction in the neurulation vertex model ([bioRxiv](https://www.biorxiv.org/content/10.1101/2024.12.31.630855v1.full)).

Neural causal responses are demonstrated but compared retrospectively. Gene knockouts and hyperactivation change closure probability and defect type in Berkhout et al., compared with known mouse phenotypes ([Berkhout et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)). Silencing neuronal populations and changing synaptic parameters change motor output in Roussel et al., compared with reported physiology ([Roussel et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)). Changing activity correlations and plasticity parameters changes synaptic selectivity in Kirchner et al., compared qualitatively with mouse data ([Kirchner et al.](https://elifesciences.org/articles/87527)). None of these is a prospective experimental test.

The single strongest environment-level causal comparison is the fetal brain-body model's intrauterine versus extrauterine training, which changes the number of cortical regions responding to combined visual and somatosensory input ([Embodied Brain Model](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)). It is a simulation result, but it is a controlled comparison with a clear directional prediction that could in principle be tested against preterm-infant data.

### Test 3: feedback and learning

Feedback splits into three kinds, and only one is well developed. *Intrinsic network feedback* is modelled in the chick spinal cord, where activity-dependent chloride depletion and synaptic depression generate and self-regulate episodes without sensory input ([J Neurosci](https://www.jneurosci.org/content/25/14/3601)). *Activity-dependent structural feedback* is modelled in Kirchner et al., where the consequences of activity prune and stabilize synapses and reshape dendritic arbors ([Kirchner et al.](https://elifesciences.org/articles/87527)). *Closed-loop sensorimotor feedback* is modelled only in the fetal brain-body model, where movement generates sensory input that changes cortical weights ([Embodied Brain Model](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)).

The learning criterion, persistence after input removal, is met only in simulation. Kirchner's stabilized arbors persist after the growth and pruning period, and the fetal model's cortical changes persist after the 1,000-second learning period. Neither is a demonstration in a real embryo, and neither distinguishes learning from ordinary maturation with the rigor the brief requests. Roussel's model is explicitly open-loop with respect to sensory feedback in the reviewed description, which makes it a useful negative control: it can produce coordinated movement without reafference, so movement alone does not establish a feedback loop.

Figure 2 summarises which capabilities are demonstrated dynamically, partially or imposed, and missing across the reviewed models.

![Figure 2. Which capabilities are demonstrated, imposed, or missing](./charith_figs/capability_matrix.png)

## Evidence Table

The table is split into biological scope and software and reproducibility so that neither becomes unreadable. Reproduction status is recorded as not attempted for every row, with the binding constraint noted in the accompanying text.

### Table 1. Biological scope and mechanisms

| Model | Species | Stages demonstrated | Dim. | Core mechanisms | Programmed or imposed assumptions |
|---|---|---|---|---|---|
| Cang et al. 2021 ([PLOS Comput Biol](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571)) | Mouse | Zygote to 128-cell late blastocyst | 3D | Oct4/Cdx2, Nanog/Gata6, Fgf4/Fgfr2, selective adhesion, division, cavity | Spherical geometry; synchronous divisions to 32 cells; adhesion rules assumed |
| Four simple rules ([PLOS Biol](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)) | Mouse | Cleavage/compaction to blastocyst (E2.5-E4.5) | 2D and 3D | Polarity, FGF/ERK fate choice, adhesion loss, apoptosis | Polarity by neighbour-count rule; patterning aim, not timing |
| MG# ([PLOS One](https://pmc.ncbi.nlm.nih.gov/articles/PMC8318228/)) | Mouse | Blastocyst to early egg cylinder (E4.5-E5.5) | 3D | Membrane mechanics, apical constriction, lumenogenesis | Spring lengths and apical radii prescribed; divisions omitted; no primitive endoderm or uterus |
| Ramirez-Sierra and Sokolowski ([arXiv](https://arxiv.org/html/2402.15330v2)) | Mouse | ICM fate specification (about 40 h) | 2D | Stochastic NANOG/GATA6, FGF4/ERK, membrane exchange | Static lattice; starts from undifferentiated ICM, not zygote |
| SimuCell3D ([Nat Comput Sci](https://www.nature.com/articles/s43588-024-00620-9)) | Generic; mouse examples | Tissue mechanics; growth to 125k cells | 3D | Membrane mechanics, adhesion, cortical tension, lumens, ECM | Demonstration setups; some static boundaries; no fate patterning |
| sEMTor ([Nat Commun](https://www.nature.com/articles/s41467-024-51372-z)) | Chick | Pseudostratified epithelium and EMT extrusion | 2D | Adhesion loss, basal attachment, protrusion, nuclear movement | Non-deformable matrix; no confinement; EMT events independently imposed |
| Gastruloid symmetry breaking ([bioRxiv](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621816/)) | Human gastruloid context; generic cells | Aggregate to axis formation (72 h experiments) | 3D | Short-range adhesion, long-range attraction, minimal regulatory network | Starts at 1,500 cells; prespecified radial types; designed circuit |
| Berkhout et al. ([Curr Res Toxicol](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)) | Mammalian, human-like | Planar neural plate to closed tube (about 50 h) | 2D section | GRN (SHH, BMP4, FGF8, ATRA, WNT, NOG), hinge points, apical constriction, fusion | Segmentation clock abstracted; ectoderm vector force; single cadherin variable |
| Neurulation vertex model ([bioRxiv](https://www.biorxiv.org/content/10.1101/2024.12.31.630855v1.full)) | Xenopus | Apical constriction phase (40-60 min) | 2D | Calcium flashes, actomyosin tension, stretch-sensitive channels | Prescribed calcium profiles in one-way model; no topology changes |
| Roussel et al. ([eLife](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)) | Zebrafish | Coiling, double coiling, burst and beat-and-glide swimming | 1D chains + body | Izhikevich neurons, pacemakers, electrical and chemical synapses, muscle | Several connections hypothetical; simplified body; no sensory feedback |
| Chick spinal spontaneous activity ([J Neurosci](https://www.jneurosci.org/content/25/14/3601)) | Chick | Episodic activity in E9-E11 cord | Mean-field | Chloride-mediated excitation, NKCC1 recovery, synaptic depression | Population-average; no connectivity detail; no development over time |
| Kirchner et al. ([eLife](https://elifesciences.org/articles/87527)) | Mouse comparison; cortical pyramidal model | Dendritic growth, synaptogenesis, pruning (72-144 h) | 2D | Diffusive growth cues, correlated activity, local plasticity, pruning | Assigned activity groups; simplified sheet; simplified axons |
| Embodied Brain Fetus ([Sci Rep](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)) | Human | 32-week fetus; 40-week integration test | 3D body + network | Muscles, proprioception, touch, vision, spinal circuits, cortical STDP | 32-week anatomy imposed; no cell development; simulation-only learning |
| EMFANT ([Univ. Tokyo](https://www.isi.imi.i.u-tokyo.ac.jp/public/emfant/)) | Human | Late-gestation fetus (MRI 34.5 weeks) | 3D | Muscles, touch, proprioception, spinal circuits, soft uterus | Anatomy imposed; no validation metrics; code unreleased |
| MIMo ([arXiv](https://arxiv.org/html/2312.04318v1)) | Human | 18-month-old infant body | 3D | Vision, proprioception, vestibular, touch, actuation | Rigid bodies; no brain or neurons; examples not faithful to infants |
| EmbryoMaker ([Bioinformatics](https://europepmc.org/article/MED/26342230)) | Generic | User-designed development | 2D/3D | Gene networks, signalling, division, adhesion, contraction, ECM | Initial conditions and networks user-designed |
| BETSE ([PLoS One](https://pmc.ncbi.nlm.nih.gov/articles/PMC4933718/)) | Generic | Bioelectric tissue states | 3D Voronoi | Ion transport, pumps, channels, gap junctions, extracellular transport | No anatomy, fate or neural differentiation |

### Table 2. Validation, software, licensing and reproduction

| Model | Validation | Code and data access | Licence | Reported compute | Reproduction status |
|---|---|---|---|---|---|
| Cang et al. ([PLOS Comput Biol](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571)) | Spatial imaging and single-cell expression subsets; lineage arrangement and proportions | [Code](https://github.com/yangyaw1/embryo-rule-based); GEO GSE100597 | Article CC BY; software licence not stated | Not stated | Not attempted; custom C++ subcellular-element code and multi-hour tissue runs |
| Four simple rules ([PLOS Biol](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)) | Mutant phenotypes; experimental test of ERK timing prediction | Not stated in reviewed text | Not stated | Not stated | Not attempted; no code located in reviewed text |
| MG# ([PLOS One](https://pmc.ncbi.nlm.nih.gov/articles/PMC8318228/)) | Qualitative comparison and sensitivity analysis | [Core](https://github.com/guijoe/MGSharpCore); [viewer](https://github.com/guijoe/MGSharpViewer) | Not stated | About 4 min per simulation, i7-6600, 16 GB | Not attempted; C# engine and configured scenario |
| Ramirez-Sierra and Sokolowski ([arXiv](https://arxiv.org/html/2402.15330v2)) | Constructed targets: 2:3 ratio, timing, FGF4 dependence | Not stated | CC BY 4.0 | Not stated | Not attempted; simulation-based inference pipeline |
| SimuCell3D ([Nat Comput Sci](https://www.nature.com/articles/s43588-024-00620-9)) | Young-Dupré relation; microscopy geometry comparisons | Described as open source; repository not confirmed in reviewed text | Not stated | 125k cells in one day, Xeon W-2245, 16 threads | Not attempted; large tissue benchmarks |
| sEMTor ([Nat Commun](https://www.nature.com/articles/s41467-024-51372-z)) | Neural crest observations; prior calibrated model | [Web simulator](https://semtor.github.io/); [Julia code](https://github.com/SteffenPL/sEMTor.jl) | Not stated | Not stated | Not attempted; 500-simulation campaigns |
| Gastruloid symmetry breaking ([bioRxiv](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621816/)) | Human gastruloid elongation and marker imaging; parameter sweeps | DevSim platform described; no repository in reviewed text | Preprint CC BY 4.0 | Not stated | Not attempted; preprint, code not located |
| Berkhout et al. ([Curr Res Toxicol](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)) | Retrospective comparison with mouse phenotypes | CompuCell3D platform; model code not specified | Article CC BY 4.0; code licence not stated | Not stated | Not attempted; CompuCell3D configuration and GRN required |
| Neurulation vertex model ([bioRxiv](https://www.biorxiv.org/content/10.1101/2024.12.31.630855v1.full)) | Calcium profiles fitted; area reduction matched | CelluLink open-source Python; no repository in reviewed text | Not stated | Not stated | Not attempted; CelluLink setup required |
| Roussel et al. ([eLife](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)) | Coiling frequency, duration, depolarisations, phase relationships | Not specified in reviewed text | Article CC BY; code licence not stated | Not stated | Not attempted; model files not located |
| Chick spinal spontaneous activity ([J Neurosci](https://www.jneurosci.org/content/25/14/3601)) | Electrophysiology and perturbation comparisons | XPPAUT implementation; no repository | Not stated | Not stated | Not attempted; model file not located |
| Kirchner et al. ([eLife](https://elifesciences.org/articles/87527)) | Sholl profile and wiring length compared with mouse data | Not specified in reviewed text | Not stated | Not stated | Not attempted; code not located |
| Embodied Brain Fetus ([Sci Rep](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)) | Movement and activity statistics compared with biology; MRI-informed connectivity | Code not stated | Article CC BY 4.0 | Not stated; 2.6M neurons, 5.3B synapses | Not attempted; very large network simulation |
| EMFANT ([Univ. Tokyo](https://www.isi.imi.i.u-tokyo.ac.jp/public/emfant/)) | Parameterisation from cited sources; no metrics | Code being prepared; unreleased | Not stated | Not stated | Not attempted; code unreleased |
| MIMo ([arXiv](https://arxiv.org/html/2312.04318v1)) | Anthropometric calibration; no biological validation | [Code](https://github.com/trieschlab/MIMo) | Paper arXiv licence; code licence not stated | Rigid-body real-time class | Not attempted; MuJoCo environment |
| EmbryoMaker ([Bioinformatics](https://europepmc.org/article/MED/26342230)) | Examples reported; no quantitative validation in abstract | Code at Helsinki project page | Not stated | Not stated | Not attempted; framework configuration required |
| BETSE ([PLoS One](https://pmc.ncbi.nlm.nih.gov/articles/PMC4933718/)) | Permeability, concentration, resting potential, wound signals | Project software page | Article CC BY; software licence not stated | About 10,000 cells, about 14 GB RAM | Not attempted; Python environment and tissue configuration |

## Developmental Map

The map separates what is demonstrated within a single executable model, what is proposed or assembled across models, and what is missing entirely.

| Transition | Demonstrated in one run | Proposed or assembled across models | Missing |
|---|---|---|---|
| Zygote to blastocyst | Mouse zygote to 128-cell blastocyst with fate and mechanics ([Cang et al.](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571)); rule-based blastocyst patterning ([PLOS Biology](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)) | Human blastocyst models; fluid transport and pressure coupled to fate | Human continuous model; metabolism and growth control |
| Implantation to gastrulation | Implantation mechanics from blastocyst to early egg cylinder ([MG#](https://pmc.ncbi.nlm.nih.gov/articles/PMC8318228/)); gastruloid axis formation ([bioRxiv](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621816/)) | Coupling implantation mechanics to gastrulation fate maps | Maternal and uterine signalling; primitive endoderm and placenta; continuous lineage from blastocyst |
| Gastrulation to neural induction | EMT and delamination mechanics ([sEMTor](https://www.nature.com/articles/s41467-024-51372-z)) | Spatial atlas and inferred trajectories as calibration ([HOSTA](https://www.nature.com/articles/s41556-026-02128-y); [3D CS8 embryo](https://www.cell.com/cell/fulltext/S0092-8674(24)00357-X)) | Executable human gastrulation; neural induction as a dynamic fate transition |
| Neural induction to neural tube | Human-like planar plate to closed tube with GRN and mechanics ([Berkhout et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)); apical constriction with calcium feedback ([bioRxiv](https://www.biorxiv.org/content/10.1101/2024.12.31.630855v1.full)) | Linking neural induction models to tube closure | Three-dimensional whole-embryo neurulation; continuity from gastrulation |
| Neural tube to circuits | Synaptogenesis and dendritic organization ([Kirchner et al.](https://elifesciences.org/articles/87527)); spontaneous network activity ([J Neurosci](https://www.jneurosci.org/content/25/14/3601)) | Assembling progenitor division, migration and axon guidance into one circuit | Progenitor-to-neuron lineage in a tissue model; axon guidance coupled to target selection; human circuit formation |
| Circuits to movement | Spinal circuits driving coiling and swimming ([Roussel et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)) | Coupling circuit models to 3D musculoskeletal bodies | Neuromuscular junction and muscle development; proprioceptive feedback in the same model |
| Movement to feedback and learning | Closed-loop fetal sensorimotor learning with STDP ([Embodied Brain Model](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)) | Fetal and infant platforms for embodiment ([EMFANT](https://www.isi.imi.i.u-tokyo.ac.jp/public/emfant/); [MIMo](https://arxiv.org/html/2312.04318v1)) | Learning demonstrated in a real embryo; persistence and falsification; continuity from earlier stages |

The map confirms the structural claim. Every row has strong fragments and no continuous thread. The missing column is not a list of small gaps; it is the connective tissue between the fragments.

## Rankings

Rankings weigh biological evidence, presence of feedback, stage continuity and practical reuse. An engine's theoretical capability does not count; only demonstrated use does.

### Shortlist A: continuous embryonic development

1. **Cang et al. 2021.** The only model demonstrated from a single zygote to a 128-cell blastocyst in three dimensions with coupled gene regulation and mechanics, validated against imaging and transcriptomics, with published code ([Cang et al.](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571)). It wins on continuity, which is the scarcest property in the field.
2. **Four simple rules.** The strongest causal evidence encountered in early development, because a model prediction about ERK timing was experimentally tested, and the rule-based structure is highly reusable ([PLOS Biology](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)). It ranks below Cang only because it does not begin at a single cell and is largely two-dimensional.
3. **MG#.** A fast, published three-dimensional mechanical model of implantation with source code, useful for the blastocyst-to-egg-cylinder transition ([MG# model](https://pmc.ncbi.nlm.nih.gov/articles/PMC8318228/)). It ranks third because behaviours are prescribed, divisions are omitted and the embryo is incomplete.
4. **SimuCell3D.** The best-engineered open-source three-dimensional tissue-mechanics engine, with strong numerical benchmarks and microscopy import ([SimuCell3D](https://www.nature.com/articles/s43588-024-00620-9)). It is a chassis rather than a developmental model, which caps its rank for this shortlist but makes it central to reuse.
5. **Berkhout et al.** The most biologically detailed neural-tube model, with an embedded gene regulatory network and human-like geometry ([Berkhout et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)). It ranks here because it is stage-specific, two-dimensional and retrospective in validation.
6. **sEMTor.** A focused, well-parameterised two-dimensional model of EMT and delamination with an accessible web simulator ([Nature Communications](https://www.nature.com/articles/s41467-024-51372-z)). Its narrow scope and imposed EMT events limit continuity.
7. **Gastruloid symmetry breaking.** A mechanistically clear three-dimensional model of axis formation tied to human gastruloid experiments ([Hormoz laboratory](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621816/)). It ranks last because it is a preprint, starts from 1,500 cells and has a phenomenological force model.

### Shortlist B: functional nervous-system development

1. **Roussel et al.** The most complete circuit-to-behaviour model, with a developmental sequence from coiling to swimming and comparison against zebrafish physiology ([Roussel et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)). It is ranked first on biological evidence and reuse despite lacking sensory feedback.
2. **Embodied Brain Model of the Human Foetus.** The only model that closes a sensorimotor loop through a body and environment and shows that experience changes cortical organisation ([Embodied Brain Model](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)). It ranks second because it is late-gestation and simulation-only, but it is the clearest existence proof for the feedback question.
3. **Kirchner et al.** The strongest mechanistic account of activity-dependent synaptogenesis and dendritic self-organization, with quantitative comparison to mouse data ([Kirchner et al.](https://elifesciences.org/articles/87527)). It ranks third because it is single-neuron scale and lacks a circuit.
4. **Chick spinal spontaneous activity.** A compact, experimentally grounded mechanism for how a developing network generates structured activity before sensory input ([J Neurosci](https://www.jneurosci.org/content/25/14/3601)). It ranks fourth because it is population-average and non-developmental.
5. **EMFANT.** The most complete fetal body-and-sensing platform, with spinal circuits, touch, proprioception and a soft uterus ([EMFANT](https://www.isi.imi.i.u-tokyo.ac.jp/public/emfant/)). It ranks fifth because code is unreleased and no quantitative validation is reported.
6. **MIMo.** A well-documented open-source infant sensorimotor platform useful for embodiment experiments ([MIMo](https://arxiv.org/html/2312.04318v1)). It ranks last for this shortlist because it contains no brain, neurons or biological maturation.

Berkhout et al. and the neurulation vertex models are essential upstream enablers for functional nervous-system development, but they model tube formation rather than function, so they are not ranked in this shortlist.

### Atlases and data resources, listed separately

These provide observations, inferred trajectories or predictions of cell state. They are not executable developmental mechanisms and should be used for calibration, comparison and priors.

| Resource | What it provides | Species and stages | Status |
|---|---|---|---|
| [Virtual Embryo](https://virtualembryo.ai/about) | Atlas and knowledge graph; predictive embryo as stated goal | Mouse focus; human stage browser CS1-CS23 and fetal to PCW20 ([stages](https://virtualembryo.ai/stages?species=human&stage=PCW10)) | Data layer; no demonstrated simulator |
| [HOSTA](https://www.nature.com/articles/s41556-026-02128-y) | Single-cell and spatial transcriptomics; lineage reconstruction | Human CS7-CS13 sampled; CS2-CS13 inferred | Observational; controlled access |
| [HESTA](https://db.cngb.org/hesta/help/) | Stereo-seq spatial transcriptomics | Human CS12-CS23; 13 embryos | Observational; downloadable |
| [HDBR Atlas](https://hdbratlas.org/about.html) | Histology, imaging, fetal anatomy, gene expression | Human embryonic and fetal | Observational |
| [Navigo](https://www.biorxiv.org/content/10.64898/2026.06.18.733286v1) | Generative developmental vector field and perturbation prediction | Mouse; 43 time points, 12.4M cells | Predictive model of cell state |
| [3D gastrulating human embryo](https://www.cell.com/cell/fulltext/S0092-8674(24)00357-X) | Spatial reconstruction and inferred signalling | Human CS8; one embryo | Observational snapshot |
| [C. elegans lineage resources](https://pmc.ncbi.nlm.nih.gov/articles/PMC9562942/) | Lineage tracking to about 550 cells; morphology to 350 cells | C. elegans | Imaging and reconstruction |

## Proposed CHARITH Prototype

### Architecture

The architecture should be a multi-rate coupling layer over specialised simulators, not a single monolithic model. Four layers are sufficient to start. A tissue-mechanics layer, using SimuCell3D or CompuCell3D, updates cell and tissue geometry at seconds to minutes. A gene-regulatory and signalling layer, using ODEs, Boolean networks or agent rules, updates cell state at minutes. A neural layer, using NEURON, Brian2 or Izhikevich-style equations, updates membrane and synaptic state at milliseconds. A body-and-environment layer, using MuJoCo, updates movement and contact at milliseconds to seconds. A shared state bus passes positions, forces, concentrations, voltages and weights between layers at defined intervals.

The key design rule is that no layer may inject a state that another layer should have produced. Where a state must be initialised, it is tagged as imposed and carried in the record, so that the continuity test can be applied mechanically.

### Smallest testable developmental transition

The smallest transition worth testing is mechanical control of neural-tube closure. The base is the Berkhout CompuCell3D model of a two-dimensional mid-lumbar section, which already couples a gene regulatory network to hinge-point formation and closure ([Berkhout et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)). The manipulation is a single mechanical input, tissue stiffness or apical-constriction strength, varied across a dose range while morphogen levels are held fixed. The readout is closure probability, closure time and defect type.

A positive control should run first. The four-rule blastocyst prediction, that delayed ERK activation reduces primitive endoderm, is already experimentally supported and can validate the coupling pipeline before any novel claim is made ([PLOS Biology](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)). If the pipeline cannot reproduce a known experimental result, it should not be used to generate new ones.

Success criteria are a monotonic dose-response in closure probability that matches the direction and approximate magnitude of published mouse phenotypes, and reproducibility across at least 20 seeds per condition, matching the perturbation design used in the original study ([Berkhout et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)). The mechanism would be falsified if the mechanical input produces no change in closure beyond seed variability, or a change in the opposite direction to experimental observation.

### Smallest testable neural feedback loop

The smallest loop worth testing is a spontaneous motor burst that produces a contraction, a proprioceptive signal, and a plasticity change that alters the next burst. The base is the Roussel coiling circuit, which already produces pacemaker-driven motor output and body bending ([Roussel et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)). A proprioceptive receptor is added to report muscle length or force back to the spinal circuit, and a local learning rule changes the relevant synaptic weight.

Three conditions are required: an intact loop, a disconnected loop with the sensory pathway silenced, and a replay condition in which recorded sensory input is played back independent of movement. The readout is burst timing and synaptic weight before, during and after a period of feedback.

Success criteria are a persistent change in burst timing or weight that survives removal of the sensory input, and a measurable difference between the intact and disconnected conditions that exceeds seed variability. The mechanism would be falsified if the intact and disconnected conditions are indistinguishable, or if any change decays immediately when feedback is removed, which would indicate a transient response rather than learning. Separating learning from ordinary maturation requires a no-plasticity control run over the same developmental window.

### State variables, units and update rates

| State variable | Unit | Update interval | Passed between |
|---|---|---|---|
| Membrane potential | mV | 0.1 ms | Neural layer to neural layer |
| Intracellular calcium | micromolar | 1 ms | Neural and mechanics layers |
| Intracellular chloride | mM | 10 ms | Neural layer |
| Synaptic weight | dimensionless | 100 ms | Neural layer to plasticity |
| Muscle activation | 0-1 | 1 ms | Neural to body layer |
| Muscle force | micronewton | 1 ms | Body layer |
| Joint angle and position | radian, micrometre | 1 ms | Body layer to mechanics |
| Tissue stiffness | kilopascal | 1 s | Mechanics layer |
| Cell position | micrometre | 1 s | Mechanics to signalling |
| Morphogen concentration | nanomolar | 1-60 s | Signalling to mechanics and neural |
| Gene expression | mRNA copies or arbitrary units | 60 s | Signalling layer |
| Developmental clock | hours post-fertilization | 60 s | All layers |

The intervals reflect the physics: electrical dynamics are fast, mechanical relaxation is slower, diffusion and gene expression are slower still. Coupling should be explicit and conservative, so that a force applied by a muscle is the same force sensed by a receptor, and a morphogen consumed by a cell is removed from the field.

### Comparison data and success criteria

Comparison data should be stage-matched and species-matched. Human calibration should use HOSTA for CS7 to CS13 molecular and spatial patterns ([HOSTA](https://www.nature.com/articles/s41556-026-02128-y)), HESTA for CS12 to CS23 organ-level spatial patterns ([HESTA](https://db.cngb.org/hesta/help/)), HDBR for histology and anatomy ([HDBR](https://hdbratlas.org/about.html)), and the CS8 gastrulation reconstruction for early spatial organisation ([Cell](https://www.cell.com/cell/fulltext/S0092-8674(24)00357-X)). Mouse calibration should use the blastocyst data and phenotypes cited by the source models. Neural calibration should use the electrophysiological and behavioural comparisons reported by the circuit models.

A result counts as support only if it predicts an independent observation, not merely reproduces the data used to fit the model. This is the distinction between resemblance to reference images, agreement with training data, and prediction of independent experiments, and it should be recorded explicitly for every test.

## Limitations and What Remains Unverified

Several conclusions rest on abstracts or on text available through PubMed Central rather than the full published methods. Where a paper's code or model files were not located, availability is recorded as not specified rather than as absent. Software licences are frequently unstated, which is a real barrier to reuse and should be treated as a finding, not a clerical detail.

No simulation was executed, so all computational claims are the authors' reported results. Reproduction would require, at minimum, the Cang subcellular-element code and its transcriptomic inputs, a CompuCell3D installation with the Berkhout network, and substantial compute for the fetal brain-body model. These are feasible in principle but were outside the scope of this review.

The clearest unverified claims are the causal ones. The four-rule ERK prediction is reported as experimentally tested, which is strong. The neural-tube and spinal-circuit predictions are compared retrospectively with known phenotypes and physiology, which supports plausibility but not prospective predictive power. The fetal sensorimotor learning result is a simulation with no human experimental counterpart in the reviewed text. These distinctions should travel with any use of the numbers.

Finally, the review is bounded by what has been published and indexed. Negative results and abandoned models are underrepresented, so the ranking reflects demonstrated capability, not the full space of attempts.

## Plain-Language Answer

If what a developing virtual cell or neuron experiences is changed, what can today's software demonstrably predict about the embryo it becomes?

Today's software can predict local consequences, at the stage and scale it models, and only rarely can it predict something that has been independently confirmed. It can predict that delaying a specific growth signal will change the proportion of one early cell type, and that prediction has been tested in the lab ([PLOS Biology](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5507476/)). It can predict that removing a mechanical contact will change the shape of a neighbouring tissue ([MG#](https://pmc.ncbi.nlm.nih.gov/articles/PMC8318228/)), that increasing cortical tension will disrupt a cell sheet ([SimuCell3D](https://www.nature.com/articles/s43588-024-00620-9)), that a gene knockout will change the probability and type of a neural-tube defect ([Berkhout et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/)), that changing synaptic parameters will change a swimming rhythm ([Roussel et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8492062/)), and that correlated activity will shape which synapses survive ([Kirchner et al.](https://elifesciences.org/articles/87527)).

It can even predict, in simulation, that growing up in a different sensory environment will change how a cortex responds to combined sight and touch ([Embodied Brain Model](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/)). But it cannot take a change in what a cell experiences at fertilization or gastrulation and predict the nervous system that will emerge. No executable model carries the same cells, lineage and physical state from one cell to a functioning circuit, and the field's own multiscale review says as much ([npj Systems Biology and Applications](https://pmc.ncbi.nlm.nih.gov/articles/PMC13675182/)). The predictions are real but modular. The embryo, as a connected whole, is still beyond reach.
