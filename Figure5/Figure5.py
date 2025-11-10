import numpy as np
import matplotlib.pyplot as plt

fig, axs = plt.subplots(2, 1, figsize=(8,6.5), gridspec_kw={'height_ratios':[1,1]}, sharex=True, sharey=True)
ax_smooth = axs[1]
ax_bursty = axs[0]

### FIRE-2
## high-redshift
x      = np.load('./FIRE/redshifts.npy')
y      = np.load('./FIRE/median_grad.npy')
y_down = np.load('./FIRE/16th_percentile_grad.npy')
y_up   = np.load('./FIRE/84th_percentile_grad.npy')

ax_bursty.plot(x,y,color='red',lw=3)
ax_bursty.fill_between(x, y_up, y_down, color='red', alpha=0.25)

## core
x      = np.load('./FIRE/core_redshifts.npy')
y      = np.load('./FIRE/core_median_grad.npy')
y_down = np.load('./FIRE/core_16th_percentile_grad.npy')
y_up   = np.load('./FIRE/core_84th_percentile_grad.npy')

ax_bursty.errorbar(x, y, yerr=[y-y_down, y_up-y], color='red', marker='d',linestyle='none')

### SPICE 
## Bursty
x      = np.load('./SPICE_Bursty/redshifts.npy')
y      = np.load('./SPICE_Bursty/median_grad.npy')
y_down = np.load('./SPICE_Bursty/16th_percentile_grad.npy')
y_up   = np.load('./SPICE_Bursty/84th_percentile_grad.npy')

ax_bursty.errorbar(x, y, yerr=[y-y_down, y_up-y], color='yellow', marker='d',linestyle='none')

## Smooth
x      = np.load('./SPICE_Smooth/redshifts.npy')
y      = np.load('./SPICE_Smooth/median_grad.npy')
y_down = np.load('./SPICE_Smooth/16th_percentile_grad.npy')
y_up   = np.load('./SPICE_Smooth/84th_percentile_grad.npy')

ax_smooth.errorbar(x, y, yerr=[y-y_down, y_up-y], color='cyan', marker='d',linestyle='none')

### Thesan 
## Zoom
x      = np.load('./Thesan_Zoom/redshifts.npy')
y      = np.load('./Thesan_Zoom/median_grad.npy')
y_down = np.load('./Thesan_Zoom/16th_percentile_grad.npy')
y_up   = np.load('./Thesan_Zoom/84th_percentile_grad.npy')

ax_bursty.plot(x,y,color='darkorange',lw=3)
ax_bursty.fill_between(x, y_up, y_down, color='darkorange', alpha=0.25)

## Box
x      = np.load('./Thesan_Box/redshifts.npy')
y      = np.load('./Thesan_Box/median_grad.npy')
y_down = np.load('./Thesan_Box/16th_percentile_grad.npy')
y_up   = np.load('./Thesan_Box/84th_percentile_grad.npy')

ax_smooth.plot(x,y,color='blue',lw=3)
ax_smooth.fill_between(x, y_up, y_down, color='blue', alpha=0.25)

### Flip and label axes
ax_smooth.axhline(0.0, color='k', ls='--')
ax_bursty.axhline(0.0, color='k', ls='--')
xmin, xmax = ax_smooth.get_xlim()
ax_smooth.set_xlim(11.5, xmin)
ax_smooth.set_ylim(-0.55, 0.3)

ax_smooth.set_xlabel('Redshift')
ax_smooth.set_ylabel('Gradient [dex/kpc]')
ax_bursty.set_ylabel('Gradient [dex/kpc]')

ax_smooth.text(0.95,0.95,'Smooth Models',transform=ax_smooth.transAxes,ha='right',va='top')
ax_bursty.text(0.95,0.95,'Bursty Models',transform=ax_bursty.transAxes,ha='right',va='top')

### Save fig
plt.tight_layout()
plt.subplots_adjust(hspace=0.0)
plt.savefig('Figure5.pdf',bbox_inches='tight')
plt.close()