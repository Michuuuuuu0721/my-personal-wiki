# Photosynthesis

**Photosynthesis** is an anabolic process in which light energy is trapped by chlorophyll and converted into chemical energy stored in organic molecules (carbohydrates).

$$\ce{6CO2 + 6H2O ->[\text{light}][\text{chlorophyll}] C6H12O6 + 6O2}$$

---

## Structural Adaptations for Photosynthesis (What, How & Why)

### [[biology/chloroplast|Chloroplast]] Adaptations

| Structure | Adaptation | Functional Significance (Why?) |
| :--- | :--- | :--- |
| **Thylakoid membranes** | Extensively folded into stacks called **grana** (connected by intergranal lamellae) | Provides a **large surface area** to pack more [[biology/chlorophyll|chlorophyll]] molecules, electron carriers, and [[biology/atp|ATP]] synthase enzymes for maximum light absorption and photophosphorylation. |
| **Stroma** | Jelly-like fluid surrounding the thylakoids | Contains high concentrations of **enzymes** (e.g., RuBisCO) to catalyze the [[biology/calvin-cycle|Calvin cycle]], and lies directly next to thylakoids for rapid diffusion of ATP and $\text{NADPH}$. |
| **Starch grains & lipid droplets** | Present inside the stroma | Allows immediate, osmotically inactive **temporary storage** of excess photosynthetic products without lowering the water potential of the chloroplast. |
| **Double membrane** | Thin, selectively permeable outer and inner membranes | Allows rapid diffusion of $\ce{CO2}$ in and $\ce{O2}$ out while compartmentalizing enzymes and substrates. |

### Leaf Adaptations (Connecting Unit 9/10 & Unit 21)
* **Broad, flat lamina & thin blade:** Maximizes surface area for light absorption and shortens the diffusion distance for $\ce{CO2}$ to reach photosynthetic mesophyll cells.
* **Palisade mesophyll arrangement:** Cylindrical cells packed tightly beneath the upper epidermis, filled with numerous chloroplasts that can move (cyclosis) toward optimal light or away from damaging intense light.
* **Spongy mesophyll & air spaces:** Loosely packed cells with large interconnected air spaces allow rapid gas diffusion ($\ce{CO2}$ in, $\ce{O2}$ out) to all mesophyll cells.
* **Transparent cuticle & upper epidermis:** Allows sunlight to pass through to the palisade layer without obstruction while preventing excessive water loss.
* **Vascular bundles (xylem & phloem):** Xylem supplies water (raw material for photolysis) and mineral ions; phloem translocates sucrose away so product accumulation does not inhibit photosynthesis.

---

## Stage 1: Photochemical Reactions (Light-Dependent Stage)
* **Location:** Thylakoid membrane.
* **How & Why It Happens:**
  1. **Photoactivation of chlorophyll:** When chlorophyll absorbs photons of red or blue-violet light, electrons are excited to a higher energy level and emitted from the chlorophyll molecule (leaving chlorophyll positively charged / oxidized).
  2. **Electron Transport Chain (ETC) & Photophosphorylation:** Excited electrons pass along a series of electron carriers embedded in the thylakoid membrane. As electrons move down energy levels, energy is released and used to pump $\text{H}^+$ across the membrane, driving **photophosphorylation** ($\text{ADP} + \text{P}_i \rightarrow \text{ATP}$).
  3. **Photolysis of water:** Light energy splits water molecules into hydrogen ions ($\text{H}^+$), electrons ($e^-$), and oxygen ($\ce{O2}$):
     $$\ce{2H2O -> 4H+ + 4e- + O2}$$
     * **Why $e^-$ is needed:** Replaces the electrons lost from chlorophyll so chlorophyll returns to its ground state and can absorb light again.
     * **Fate of $\ce{O2}$:** Used in [[biology/respiration|aerobic respiration]] or diffuses out through stomata as a by-product.
  4. **Reduction of $\text{NADP}$:** At the end of the ETC, $\text{NADP}$ combines with $\text{H}^+$ and $e^-$ to form **$\text{NADPH}$** (reduced NADP), carrying reducing power to the stroma.

---

## Stage 2: Calvin Cycle (Light-Independent Stage)
* **Location:** Stroma of the chloroplast. *(Note: Does not require light directly, but stops quickly in the dark because it depends on continuous supply of ATP and $\text{NADPH}$ from Stage 1.)*

### Step-by-Step Mechanism
1. **Carbon Dioxide Fixation:** $\ce{CO2}$ (diffusing from air spaces into the stroma) combines with a **5-carbon compound, ribulose bisphosphate (RuBP)**, catalyzed by the enzyme **RuBisCO**, forming an unstable 6-C intermediate that immediately splits into two molecules of a **3-carbon compound (phosphoglycerate / PGA)**.
2. **Reduction of 3-C Compound:** Each PGA molecule is phosphorylated by **[[biology/atp|ATP]]** (providing energy) and reduced by **$\text{NADPH}$** (donating hydrogen/electrons) to form **triose phosphate (TP)**, a 3-carbon sugar.
3. **Regeneration of RuBP:** Out of every 6 molecules of triose phosphate formed (from 3 turns fixing 3 $\ce{CO2}$), **5 molecules of TP** are rearranged using **ATP** to regenerate 3 molecules of **RuBP (5-C)** so carbon fixation can continue. The remaining **1 molecule of TP** is the net gain used to synthesize organic food molecules.

### Further Fates & Products of Triose Phosphate (TP)
A frequent HKDSE question asks how plants make proteins, lipids, and nucleic acids if photosynthesis only produces carbohydrates:

| Final Product | Biochemical Pathway & Required Additional Chemicals | Source of Additional Chemicals |
| :--- | :--- | :--- |
| **Glucose & Sucrose** | Two TP (3-C) molecules combine to form **glucose (6-C)**. Glucose combines with fructose to form **sucrose** (non-reducing, soluble transport sugar). | Synthesized directly from C, H, O in TP. |
| **Starch & Cellulose** | Multiple glucose molecules condense into **starch** (insoluble storage in chloroplast/amyloplasts) or **cellulose** (structural cell wall). | Synthesized directly from glucose units. |
| **Lipids (Triglycerides & Phospholipids)** | TP is converted into **glycerol** and **fatty acids** (via acetyl-CoA), which condense into triglycerides. Phospholipids also require **phosphate ions ($\ce{PO4^{3-}}$)**. | **Phosphate ions ($\ce{PO4^{3-}}$)** absorbed from soil water by roots via active transport. |
| **Amino Acids & Proteins** | TP is converted into organic acids (carbon skeletons), which combine with **nitrate ions ($\ce{NO3^-}$)** or **ammonium ions ($\ce{NH4^+}$)** to form **amino acids**, then polymerized at ribosomes into **proteins** (enzymes, structural proteins). | **Nitrate / ammonium ions** absorbed from soil water by roots via active transport (and transported up via xylem). |
| **Nucleic Acids (DNA/RNA) & Chlorophyll** | TP provides carbon skeletons (ribose/deoxyribose sugars), combined with **nitrate ions ($\ce{NO3^-}$)** (for nitrogenous bases/porphyrin ring), **phosphate ions ($\ce{PO4^{3-}}$)** (for DNA/RNA backbone), and **magnesium ions ($\ce{Mg^{2+}}$)** (central atom of chlorophyll). | **$\ce{NO3^-}$, $\ce{PO4^{3-}}$, and $\ce{Mg^{2+}}$** absorbed from soil water by roots. |

---

## Limiting Factors & Compensation Point
* **Law of Limiting Factors:** When a chemical process depends on more than one essential condition, its rate is limited by the factor that is nearest to its minimum value.
* **Graph Analysis Strategy (HKDSE Standard):**
  * **Rising phase:** The factor on the x-axis is the **limiting factor**; increasing it increases the rate proportionally.
  * **Plateau phase:** The factor on the x-axis is **no longer limiting**; another factor (specify it—e.g., $\ce{CO2}$ concentration or temperature) has become the limiting factor.
* **[[biology/compensation-point|Compensation Point]]:** The light intensity at which the **rate of photosynthesis equals the rate of [[biology/respiration|respiration]]**, resulting in **zero net gas exchange** between the plant and the atmosphere.
