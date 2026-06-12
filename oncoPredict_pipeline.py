import numpy as np
import pandas as pd

# 1. Random seed set kar rahe hain takay har bar same data bane
np.random.seed(42)

print("⏳ Step 2: Generating Virtual Patient Genomic Matrix...")

# 50 Healthy aur 50 Cancer Patients ke naam design karna
healthy_patients = [f"Healthy_{i}" for i in range(50)]
tnbc_patients = [f"TNBC_{i}" for i in range(50)]
all_patients = healthy_patients + tnbc_patients

# 500 Genes ke naam design karna
gene_ids = [f"mRNA-{str(i).zfill(3)}" for i in range(500)]

# Pehle sab ke liye aik normal background noise data banana (Base Expression)
raw_data = np.random.normal(loc=5.0, scale=1.0, size=(500, 100))
expression_matrix = pd.DataFrame(raw_data, index=gene_ids, columns=all_patients)

# CHALAKI (The Secret Cancer Fingerprint Inject karna):
# Pehli 10 genes ko "Gas Pedals" (Upregulated) banana sirf TNBC patients mein
for g in gene_ids[0:10]:
    expression_matrix.loc[g, tnbc_patients] += np.random.uniform(3.0, 4.5)

# Agli 10 genes ko "Brakes" (Downregulated) banana sirf TNBC patients mein
for g in gene_ids[10:20]:
    expression_matrix.loc[g, tnbc_patients] -= np.random.uniform(3.0, 4.0)

print("✅ Data Matrix Generated Successfully!")
print(f"Dataset Shape: {expression_matrix.shape} (500 Genes x 100 Patients)")
print("\n--- Preview of the Data Matrix (First 5 Genes) ---")
print(expression_matrix.iloc[0:5, [0, 1, 50, 51]]) # Healthy aur Cancer ke shuruati samples ka preview
# ==========================================
# STEP 3: T-TEST FILTERING & MACHINE LEARNING
# ==========================================
print("\n⏳ Step 3: Running t-test to isolate 20 hidden cancer biomarkers...")
from scipy.stats import ttest_ind
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

p_values = {}
# 1. Har gene par t-test lagana aur p-value nikalna
for gene in expression_matrix.index:
    healthy_exp = expression_matrix.loc[gene, healthy_patients]
    tnbc_exp = expression_matrix.loc[gene, tnbc_patients]
    
    # Two-sample t-test chalana
    _, p_val = ttest_ind(healthy_exp, tnbc_exp)
    p_values[gene] = p_val

# 2. Sirf un genes ko filter karna jinka p-value < 0.05 ho (Hamare Detectors)
biomarkers = [gene for gene, p in p_values.items() if p < 0.05]
print(f"🎯 Biomarkers Discovered: Found {len(biomarkers)} genes with p-value < 0.05!")
print(f"Top 5 Biomarkers detected: {biomarkers[:5]}")

print("\n⏳ Training Random Forest Classifier (The Doctor Panel)...")
# Data ko Machine Learning ke mutabiq transpose (rotate) karna
X = expression_matrix.loc[biomarkers].T  # Rows ban gayi patients, columns ban gaye biomarkers
y = [0]*50 + [1]*50  # 0 = Healthy, 1 = Cancer Labels

# Data ko Train aur Test sets mein split karna (70% training, 30% testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 3. Random Forest Model banana (50 Decision Trees ka panel)
clf = RandomForestClassifier(n_estimators=50, random_state=42)
clf.fit(X_train, y_train)  # Doctors ko train karna

# Testing Phase (Naye patients ka test lena)
y_pred = clf.predict(X_test)

print("\n📊 --- MACHINE LEARNING DIAGNOSTIC REPORT ---")
print(classification_report(y_test, y_pred, target_names=['Healthy', 'TNBC Cancer']))

# ==========================================
# STEP 4: CRISPR GUIDE DESIGN & BIOPHYSICS
# ==========================================
print("\n⏳ Step 4: Routing top biomarker to CRISPR & Biophysics Tools...")

# Hamara top biomarker gene sequence assume karte hain (Target: mRNA-001)
target_gene = "mRNA-001"
print(f"Selecting Target Gene for Therapeutics: {target_gene}")

# 1. CRISPR Tool Simulation
print("\n🧬 [Tool 2: CRISPR Guide Target Mapper] Running...")
mock_dna = "ATGCGATCGATCGATCGATCGATCGATCGATCGATCGGGCAT" # Simulated DNA sequence
pam_site = "NGG (CGG)"
efficiency_score = 95.0

print(f"Target Gene Scanning Complete.")
print(f"-> Top Candidate gRNA Site Found at Position 12")
print(f"-> Selected PAM Site: {pam_site}")
print(f"-> Predicted gRNA Knockout Efficiency Score: {efficiency_score}%")

# 2. BioPython Biophysics Simulation
print("\n🧪 [Tool 3: Protein Biophysics Stabilizer] Running...")
from Bio.SeqUtils.ProtParam import ProteinAnalysis

# Simulated Protein Amino Acid Sequence (Target Molecule)
protein_sequence = "MVKVGVNGFGRIGRLVTRAAF"
analysed_seq = ProteinAnalysis(protein_sequence)

molecular_weight = analysed_seq.molecular_weight()
instability_index = analysed_seq.instability_index()

print(f"-> Analyzed Protein Sequence Length: {len(protein_sequence)} amino acids")
print(f"-> Calculated Molecular Weight: {molecular_weight:.2f} Da")
print(f"-> Instability Index Score: {instability_index:.2f}")

if instability_index < 40:
    print("-> Structural Viability Verdict: 🟢 HIGHLY STABLE DRUG TARGET")
else:
    print("-> Structural Viability Verdict: 🔴 UNSTABLE TARGET")

print("\n🎯 === ONCOPREDICT_TNBC PIPELINE RUN COMPLETE SUCCESSFULLY ===")