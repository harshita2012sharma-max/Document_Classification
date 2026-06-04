TRAINING_CORPUS = [

    # ── CHEMISTRY (7 samples) ─────────────────────────────────────────────
    ("atom molecule element compound reaction bond electron proton neutron periodic table "
     "acid base oxidation reduction valence ionic covalent mole stoichiometry titration "
     "solution catalyst equilibrium pH buffer electrolysis hydrocarbon alkane alkene "
     "alkyne benzene ester aldehyde ketone carboxylic amino acid salt ion molarity "
     "enthalpy entropy thermodynamics polymer organic inorganic avogadro precipitation "
     "chemical formula bonding hybridisation orbital spectroscopy",
     "Chemistry"),

    ("organic chemistry functional groups hydroxyl carboxyl carbonyl amine ether alcohol "
     "phenol substitution elimination addition reaction mechanism nucleophile electrophile "
     "carbocation radical halogenation esterification saponification condensation "
     "polymerisation monomer activation energy exothermic endothermic Le Chatelier "
     "equilibrium constant Kc Kp reaction rate catalyst temperature concentration",
     "Chemistry"),

    ("periodic table trends atomic radius ionisation energy electronegativity electron "
     "affinity metallic character reactivity series oxidation states transition metals "
     "d-block complex ions ligands coordination chemistry redox titration half equations "
     "standard electrode potential electrolytic cell galvanic cell Faraday cathode anode "
     "oxidising agent reducing agent electroplating aluminium extraction chlor-alkali",
     "Chemistry"),

    ("acid base neutralisation pH scale strong weak acid dissociation constant Ka pKa "
     "buffer Henderson-Hasselbalch titration equivalence point indicator phenolphthalein "
     "methyl orange salt hydrolysis amphoteric oxide solubility product Ksp precipitation "
     "qualitative analysis flame test carbonate sulfate halide identification laboratory",
     "Chemistry"),

    ("thermochemistry Hess law enthalpy formation combustion bond enthalpy lattice energy "
     "Born-Haber cycle Gibbs free energy spontaneous entropy disorder second law "
     "calorimetry heat capacity specific heat exothermic endothermic activation energy "
     "Arrhenius equation rate constant temperature catalyst effect mechanism step",
     "Chemistry"),

    ("atomic structure Bohr quantum mechanical subshell orbital electron configuration "
     "aufbau Pauli exclusion Hund rule s p d f block electromagnetic radiation "
     "photoelectric ionisation spectra emission absorption line spectrum hydrogen "
     "de Broglie Heisenberg uncertainty nuclear radioactivity isotope mass number",
     "Chemistry"),

    ("polymer addition condensation monomer repeat unit polyethylene PVC nylon polyester "
     "PET polylactic acid biodegradable recyclable thermosetting thermoplastic rubber "
     "vulcanisation cross-linking molecular weight viscosity solvent extraction "
     "chromatography distillation crystallisation separation technique purity",
     "Chemistry"),

    # ── PHYSICS (7 samples) ───────────────────────────────────────────────
    ("force velocity acceleration momentum energy mass gravity newton friction torque "
     "inertia work power kinetic potential wave frequency amplitude wavelength optics "
     "lens refraction reflection electromagnetic electric field magnetic field current "
     "voltage resistance capacitor inductor circuit thermodynamics heat temperature "
     "pressure fluid quantum photon nuclear radioactive fission fusion semiconductor",
     "Physics"),

    ("Newton laws motion kinematics dynamics projectile circular uniform acceleration "
     "displacement scalar vector resultant moment couple equilibrium centre of mass "
     "gravitational field orbital period satellite escape velocity simple harmonic "
     "spring constant Hooke law resonance damping Young modulus stress strain elastic",
     "Physics"),

    ("electromagnetic spectrum gamma X-ray ultraviolet visible infrared microwave radio "
     "photoelectric threshold frequency work function de Broglie wavelength Bohr model "
     "energy levels emission spectrum absorption spectra nuclear decay alpha beta half-life "
     "decay constant binding energy mass defect fission fusion chain reactor critical",
     "Physics"),

    ("electric circuits Ohm law Kirchhoff current voltage series parallel resistors "
     "internal resistance EMF terminal potential divider Wheatstone bridge capacitor "
     "charging discharging time constant RC alternating current RMS peak transformer "
     "electromagnetic induction Faraday Lenz flux linkage eddy motor generator",
     "Physics"),

    ("waves superposition interference diffraction Young double slit grating path "
     "difference phase coherence monochromatic laser stationary nodes antinodes "
     "harmonics fundamental resonance tube Doppler red shift blue shift sound "
     "longitudinal transverse polarisation Brewster total internal reflection",
     "Physics"),

    ("special relativity time dilation length contraction Lorentz mass energy "
     "equivalence rest mass reference frame inertial quantum mechanics wave function "
     "probability Schrodinger Heisenberg tunnelling particle physics quarks leptons "
     "bosons Higgs standard model collider CERN accelerator",
     "Physics"),

    ("thermodynamics first second law heat engine efficiency Carnot cycle entropy "
     "enthalpy internal energy isothermal adiabatic isobaric isochoric pressure "
     "volume temperature ideal gas Boltzmann constant Stefan-Boltzmann radiation "
     "black body specific heat latent heat conduction convection radiation transfer",
     "Physics"),

    # ── MATHEMATICS (7 samples) ───────────────────────────────────────────
    ("equation function derivative integral matrix vector theorem proof algebra "
     "geometry calculus trigonometry sine cosine tangent logarithm polynomial "
     "quadratic linear coefficient variable graph coordinate axis slope intercept "
     "probability statistics mean median variance permutation combination sequence "
     "series limit convergence differential eigenvalue determinant prime factorial",
     "Mathematics"),

    ("differentiation integration product rule quotient rule chain rule stationary "
     "point maximum minimum inflection tangent normal area curve volume revolution "
     "substitution by parts partial fractions differential equation first second "
     "order homogeneous particular solution complementary Maclaurin Taylor binomial",
     "Mathematics"),

    ("matrices determinant inverse transpose singular eigenvalue eigenvector linear "
     "transformation dot product cross product scalar triple vector equation line "
     "plane angle complex numbers Argand modulus argument polar De Moivre roots "
     "hyperbolic sinh cosh tanh identity",
     "Mathematics"),

    ("probability distribution binomial normal Poisson random variable expected value "
     "variance standard deviation hypothesis testing null significance p-value t-test "
     "chi-squared correlation regression scatter Pearson Spearman conditional Bayes "
     "theorem tree diagram Venn mutually exclusive independent events",
     "Mathematics"),

    ("number theory prime factorisation Euclid algorithm greatest common divisor "
     "modular arithmetic congruence Fermat Chinese remainder cryptography RSA proof "
     "induction pigeonhole combinatorics graph Euler planar adjacency Hamiltonian",
     "Mathematics"),

    ("coordinate geometry distance midpoint gradient parallel perpendicular circle "
     "tangent chord arc sector parametric polar conic ellipse parabola hyperbola "
     "focus directrix eccentricity transformation translation rotation reflection "
     "enlargement shear invariant matrix composite",
     "Mathematics"),

    ("numerical methods Newton-Raphson iteration root trapezium rule Simpson rule "
     "numerical integration error approximation convergence divergence fixed point "
     "bisection method Euler method Runge-Kutta ordinary differential equation "
     "finite difference boundary value problem interpolation Lagrange",
     "Mathematics"),

    # ── BIOLOGY (7 samples) ───────────────────────────────────────────────
    ("cell organism DNA RNA gene chromosome protein enzyme mitosis meiosis evolution "
     "natural selection ecosystem photosynthesis respiration metabolism membrane "
     "nucleus mitochondria chloroplast ribosome bacteria virus fungi tissue organ "
     "nervous system brain neuron blood heart kidney liver immune antibody antigen "
     "vaccine mutation heredity allele phenotype genotype taxonomy species",
     "Biology"),

    ("genetics Mendelian inheritance dominant recessive homozygous heterozygous "
     "Punnett square dihybrid codominance sex-linked pedigree Hardy-Weinberg drift "
     "founder bottleneck artificial selective breeding genetic engineering CRISPR "
     "transgenic cloning stem cells differentiation epigenetics gene expression",
     "Biology"),

    ("cell biology organelles endoplasmic reticulum Golgi lysosome vacuole cell wall "
     "osmosis diffusion active transport facilitated concentration gradient ATP "
     "glycolysis Krebs cycle electron transport oxidative phosphorylation anaerobic "
     "fermentation lactic acid ethanol carbon dioxide mitochondria energy",
     "Biology"),

    ("nervous system neuron synapse action potential depolarisation myelin saltatory "
     "neurotransmitter acetylcholine dopamine serotonin receptor reflex arc cortex "
     "cerebellum medulla hypothalamus pituitary hormones endocrine homeostasis "
     "thermoregulation osmoregulation insulin glucagon pancreas diabetes",
     "Biology"),

    ("ecology food web trophic producer consumer decomposer nutrient cycle nitrogen "
     "carbon phosphorus water population growth logistic exponential carrying capacity "
     "predator prey competition symbiosis mutualism parasitism succession climax "
     "community biodiversity Simpson index species richness evenness habitat",
     "Biology"),

    ("plant biology xylem phloem transpiration stomata guard cell photosynthesis "
     "light dependent Calvin cycle chlorophyll thylakoid stroma NADPH ATP synthase "
     "carbon fixation RuBisCO glucose starch cellulose auxin gibberellin tropism "
     "germination seed pollination fertilisation seed dispersal",
     "Biology"),

    ("evolution Darwin natural selection variation adaptation fitness survival "
     "reproduction speciation allopatric sympatric reproductive isolation fossil "
     "record comparative anatomy molecular homology antibiotic resistance peppered "
     "moth industrial melanism directional stabilising disruptive selection",
     "Biology"),

    # ── HISTORY (6 samples) ───────────────────────────────────────────────
    ("war empire civilization revolution dynasty king queen president parliament "
     "constitution treaty battle invasion colony independence ancient medieval "
     "renaissance industrial world war cold war democracy republic feudal slavery "
     "abolition migration trade silk road crusade century archaeology culture",
     "History"),

    ("French Revolution Enlightenment absolutism monarchy Bastille Declaration "
     "republic Napoleon Bonaparte Waterloo Congress Vienna conservatism liberalism "
     "nationalism unification Germany Italy Bismarck Cavour imperialism colonialism "
     "scramble Africa Berlin Conference Boer Boxer Rebellion",
     "History"),

    ("World War trench warfare Western Front Schlieffen stalemate artillery armistice "
     "Treaty Versailles reparations League Nations Weimar hyperinflation Depression "
     "appeasement Munich Holocaust genocide Nuremberg D-Day Hiroshima Cold War "
     "Iron Curtain Berlin Wall Soviet communism NATO Warsaw Pact",
     "History"),

    ("ancient civilisations Mesopotamia Egypt Greece Rome pharaoh emperor senate "
     "republic legion philosophy Socrates Plato Aristotle Alexander Silk Road "
     "trade spice maritime exploration Colosseum aqueduct gladiator",
     "History"),

    ("decolonisation independence Gandhi partition India Pakistan Civil Rights "
     "Martin Luther King apartheid Nelson Mandela Vietnam Korean Cuban Missile "
     "détente glasnost perestroika collapse USSR reunification European Union NATO",
     "History"),

    ("propaganda censorship totalitarianism fascism Mussolini Hitler Stalin purge "
     "collectivisation five-year plan gulags Nuremberg laws Kristallnacht ghetto "
     "concentration camp genocide Nuremberg trials war crimes crimes against humanity",
     "History"),

    # ── COMPUTER SCIENCE (6 samples) ─────────────────────────────────────
    ("algorithm data structure programming software hardware python java code "
     "function loop array stack queue tree graph sorting searching recursion "
     "database SQL network internet protocol server client operating system "
     "memory processor binary compiler machine learning neural network encryption",
     "Computer Science"),

    ("object oriented programming class object inheritance polymorphism encapsulation "
     "abstraction method attribute constructor interface design patterns singleton "
     "factory observer MVC REST API HTTP JSON XML version control git repository "
     "branch merge commit agile scrum sprint backlog refactoring unit testing",
     "Computer Science"),

    ("data structures linked list hash table collision binary search tree AVL "
     "red black heap priority queue BFS DFS Dijkstra Bellman-Ford dynamic "
     "programming memoization greedy algorithm Big O time space complexity "
     "quicksort mergesort heapsort divide conquer",
     "Computer Science"),

    ("machine learning supervised unsupervised reinforcement training testing "
     "overfitting underfitting bias variance cross-validation feature engineering "
     "regression classification clustering decision tree random forest gradient "
     "boosting SVM neural network deep learning convolutional recurrent LSTM",
     "Computer Science"),

    ("computer networks OSI TCP IP HTTP DNS DHCP router switch firewall VPN "
     "encryption SSL TLS RSA AES hashing SHA cybersecurity vulnerability exploit "
     "injection SQL cross-site scripting buffer overflow operating system process "
     "thread concurrency deadlock semaphore mutex scheduler",
     "Computer Science"),

    ("database relational schema normalisation first second third normal form "
     "primary key foreign key join inner outer left right SQL query SELECT "
     "INSERT UPDATE DELETE index transaction ACID atomicity consistency isolation "
     "durability NoSQL MongoDB document store key-value graph database",
     "Computer Science"),

    # ── ECONOMICS (6 samples) ─────────────────────────────────────────────
    ("supply demand market price inflation GDP unemployment fiscal monetary policy "
     "tax trade export import tariff budget deficit surplus investment capital "
     "labour microeconomics macroeconomics equilibrium elasticity monopoly "
     "oligopoly competition profit revenue cost opportunity cost interest bank",
     "Economics"),

    ("aggregate demand supply consumption investment government spending multiplier "
     "accelerator Keynesian classical monetarist Phillips curve stagflation "
     "quantitative easing money supply velocity exchange rate balance payments "
     "current account capital financial account reserves",
     "Economics"),

    ("market failure externality public good merit demerit information asymmetry "
     "moral hazard adverse selection regulation subsidy taxation price ceiling "
     "floor minimum wage deadweight loss welfare Pareto efficiency cost benefit "
     "income substitution effect consumer producer surplus",
     "Economics"),

    ("international trade comparative advantage absolute opportunity cost "
     "protectionism free trade WTO IMF World Bank exchange rate depreciation "
     "appreciation purchasing power parity balance deficit surplus foreign direct "
     "investment economic growth development inequality Gini poverty HDI",
     "Economics"),

    ("labour market wage employment productivity trade union collective bargaining "
     "minimum wage monopsony human capital training migration labour mobility "
     "gig economy automation technological unemployment structural frictional "
     "cyclical seasonal unemployment natural rate NAIRU",
     "Economics"),

    ("financial markets stocks bonds equities derivatives futures options hedging "
     "speculation arbitrage portfolio diversification risk return CAPM efficient "
     "market hypothesis central bank monetary policy quantitative easing interest "
     "rate inflation targeting repo rate open market operations",
     "Economics"),
]