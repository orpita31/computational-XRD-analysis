import matplotlib.pyplot as plt
import pandas as pd
from pymatgen.analysis.diffraction.xrd import XRDCalculator
from pymatgen.core import Structure
structure=Structure.from_file("Al.cif")
calculator=XRDCalculator(wavelength="CuKa")
pattern=calculator.get_pattern(structure)
#to find hkls 
hkl_list=[]
for peak in pattern.hkls:
    hkl=peak[0]["hkl"]
    hkl_list.append(hkl)
data={"2theta":pattern.x,
      "intensity(a.u)":pattern.y,
      "hkls":hkl_list,
      "d_hkls":pattern.d_hkls}
df=pd.DataFrame(data)
print(df)
df.to_csv("Al_XRD_peaks.csv", index=False)
plt.figure(figsize=(10, 5))
plt.stem(pattern.x,pattern.y)
plt.xlabel("2 theta (degree)")
plt.ylabel("intensity(a.u.)")
plt.title("Theoretical XRD pattern of Aluminium")
plt.grid(alpha=.3)
plt.tight_layout()
plt.show()
