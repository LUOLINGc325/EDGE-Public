#!/usr/bin/env python3
"""Draw the exact three-load witness from Example 8.9 (no simulated data)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / 'figures'
FIG.mkdir(parents=True, exist_ok=True)
TEAL, ORANGE, INK = '#135e75', '#c67525', '#182d3c'


def resistor(ax, x, y1, y2, label):
    ax.plot([x, x], [y1, y1-.22], color=INK, lw=1.7)
    box = FancyBboxPatch((x-.13, y2+.22), .26, y1-y2-.44,
                        boxstyle='square,pad=0', facecolor='white',
                        edgecolor=INK, linewidth=1.6)
    ax.add_patch(box)
    ax.plot([x, x], [y2+.22, y2], color=INK, lw=1.7)
    ax.text(x+.22, (y1+y2)/2, label, va='center', fontsize=11, color=INK)


def main():
    fig, ax = plt.subplots(figsize=(10.4, 4.25), layout='constrained')
    ax.set_xlim(-.9, 7.15)
    ax.set_ylim(-1.0, 3.4)
    ax.axis('off')
    xs = [0., 3., 6.]
    sources = [r'$V_1=23/11$', r'$V_2=19/10$', r'$V_3=2$']
    loads = [r'$p_1=12/11$', r'$p_2=9/10$', r'$p_3=1$']
    for i, (x, source, load) in enumerate(zip(xs, sources, loads), 1):
        ax.add_patch(Circle((x, 2.7), .22, facecolor='white', edgecolor=TEAL, lw=2))
        ax.text(x, 2.7, '+', ha='center', va='center', fontsize=13, color=TEAL)
        ax.text(x, 3.08, source, ha='center', color=INK, fontsize=12)
        resistor(ax, x, 2.48, 1.15, rf'$k_{i}=1$')
        ax.plot([x, x], [1.15, .9], color=INK, lw=1.8)
        ax.add_patch(Circle((x, .9), .18, facecolor=TEAL, edgecolor='white', lw=1.3, zorder=5))
        ax.text(x, .9, str(i), color='white', ha='center', va='center', fontsize=11, zorder=6)
        ax.annotate('', xy=(x, .05), xytext=(x, .69),
                    arrowprops={'arrowstyle':'-|>', 'color':TEAL, 'lw':1.7})
        ax.text(x, -.2, load, ha='center', color=INK, fontsize=12)
    ax.plot([.18, 2.82], [.9, .9], color=ORANGE, lw=3.5)
    ax.plot([3.18, 5.82], [.9, .9], color=INK, lw=2)
    ax.text(1.5, 1.18, r'$g_{12}\in[1/2,\,3/2]$', ha='center', color=ORANGE, fontsize=12)
    ax.text(1.5, .53, 'uncertain line', ha='center', color=ORANGE, fontsize=10)
    ax.text(4.5, 1.18, r'$g_{23}=1$', ha='center', color=INK, fontsize=12)
    ax.text(4.5, .53, 'fixed line', ha='center', color=INK, fontsize=10)
    ax.text(3, -.67,
            r'Test demand $q=p+(1/20\,000\,000)\mathbf{1}$: endpoints feasible; $g_{12}=1$ infeasible.',
            ha='center', color=INK, fontsize=11)
    ax.set_title('Three-load exact witness: an interior conductance rejects the sampled demand',
                 fontsize=13, color=INK, pad=14)
    fig.text(.5, .007, 'All sources and loads use a common reference node (omitted); normalized circuit units.',
             ha='center', color='#536270', fontsize=9)
    for suffix in ['png', 'pdf']:
        fig.savefig(FIG / ('three_load_circuit.' + suffix), dpi=190)
    plt.close(fig)
    print('Created exact three-load circuit diagram (PNG and PDF).')


if __name__ == '__main__':
    main()
