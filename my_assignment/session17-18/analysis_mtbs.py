import pandas as pd, matplotlib.pyplot as plt
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, rdMolDescriptors
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from pathlib import Path
#load dataset
DATA = Path(__file__).parent / "mtbs_tropical_annotations.tsv"
OUT = Path(__file__).parent
df = pd.read_csv(DATA, sep="\t")
df = df[df["structure_smiles"].notna() & (df["structure_smiles"] != "")] # Keep only rows that have a valid, non-empty SMILES structure.
#group identical chemical structures
mode = lambda s: s.mode().iat[0] if not s.mode().empty else None # Define a function to get the most frequent value in a series
cmp = (df.groupby("structure_smiles") 
              .agg(pathway=("structure_taxonomy_npclassifier_01pathway", mode),
                   superclass=("structure_taxonomy_npclassifier_02superclass", mode),
                   n_features=("feature_id", "nunique"))
              .reset_index())#group via SMILES and record the most frequent pathway and superclass
#calculate chemical descriptors using RDKit
def desc(smi):
    m = Chem.MolFromSmiles(smi)
    if m is None: return pd.Series(dtype=float)
    return pd.Series({
        "Fsp3": rdMolDescriptors.CalcFractionCSP3(m),
        "MW": Descriptors.MolWt(m),
        "logP": Crippen.MolLogP(m),
        "TPSA": rdMolDescriptors.CalcTPSA(m),
        "HBD": rdMolDescriptors.CalcNumHBD(m),
        "HBA": rdMolDescriptors.CalcNumHBA(m),
        "RotB": rdMolDescriptors.CalcNumRotatableBonds(m),
    })

cmp = pd.concat([cmp, cmp["structure_smiles"].apply(desc)], axis=1).dropna(subset=["MW"])#Calculate descriptors for each unique SMILES, combine with existing data
cols = ["Fsp3","MW","logP","TPSA","HBD","HBA","RotB"]
#Initial PCA
pcs = PCA(2).fit(StandardScaler().fit_transform(cmp[cols]))
xy = pcs.transform(StandardScaler().fit_transform(cmp[cols]))
#Select structures with one pathway label
single = cmp[~cmp["pathway"].astype(str).str.contains(r"\|")]
top = single["pathway"].value_counts().head(7).index
sub = single[single["pathway"].isin(top)].copy()
#Perform PCA on the selected structures
Z = StandardScaler().fit_transform(sub[cols])
pcs = PCA(2).fit(Z); xy = pcs.transform(Z)
sub["x"], sub["y"] = xy[:,0], xy[:,1]
#Examine PCA loadings and explained variance
loadings = pd.DataFrame(pcs.components_.T, index=cols, columns=["PC1", "PC2"])
print(loadings.round(2))
print(pcs.explained_variance_ratio_.round(3))
loadings.to_csv(OUT / "pca_loadings.csv")
#Graph generation
fig, ax = plt.subplots(1, 2, figsize=(13, 5.5), constrained_layout=True)
for p, g in sub.groupby("pathway"):
    ax[0].scatter(g.x, g.y, s=6, alpha=0.3, label=f"{p} (n={len(g)})")
ax[0].set_xlabel(f"PC1 ({pcs.explained_variance_ratio_[0]:.2%})")
ax[0].set_ylabel(f"PC2 ({pcs.explained_variance_ratio_[1]:.2%})")
ax[0].legend(fontsize=7, markerscale=3, loc="upper right")

order = sub.groupby("pathway")["TPSA"].median().sort_values().index
ax[1].boxplot([sub.loc[sub.pathway == p, "TPSA"] for p in order],
              tick_labels=order, showfliers=False)
ax[1].tick_params(axis="x", rotation=45, labelsize=8)
ax[1].set_ylabel("TPSA (Å²)")
fig.savefig(OUT / "figure1.png", dpi=300, bbox_inches="tight")