import matplotlib.pyplot as plt
import numpy as np
data=np.loadtxt("hbond.dat")
wt_of_wa=data[:,0]
no_of_hbond=data[:,1]
plt.figure(figsize=(6, 4.5), dpi=300)
plt.plot(wt_of_wa,no_of_hbond,color='blue',linewidth=2, marker='o', markersize=6, markerfacecolor='white',
         markeredgecolor='blue')
plt.xlim(5,30)
plt.ylim(0.8,2.8)
plt.xticks(np.arange(5,30.01,5))
plt.yticks(np.arange(0.80,2.801,0.4))
plt.xlabel('wt% of $H_2O$')
plt.ylabel(r'$\langle n_{HB} \rangle$')
plt.title('Hydrogen Bond Analysis')
plt.text(6, 2.6, '$H_2O-H_2O$', fontsize=12, style='italic')
plt.grid(True, linestyle='--', alpha=0.3)
plt.tight_layout()
plt.savefig('hbond_analysis.png', dpi=600, bbox_inches='tight')



plt.show()
