Python 3 with NumPy, SciPy and Matplotlib. Run audit-count-compression.py, instrument_rates.py, reproduce.py, positive_background.py --output positive_background_results.csv, and generate_positive_figure.py from the archive directory. The CSV files contain theoretical outputs, not experimental data.

Version 1.1.0: Run python budget_comparison.py to reproduce both budget exponents in Section 2.

Version 2.0.0 (paper revision): the numerical results are unchanged. Three checking/documentation fixes were applied: the instrument_rates.py docstring now refers to Figure 1; positive_background.py prints the vacuum exponent at 9 digits and reports a non-binding saturation instead of clipping a negative value; reproduce.py asserts the alternative-hypothesis budget as well as the null budget.

Version 3.0.0 (PRX Quantum revision): the numerical results and the three fixes are unchanged. The paper and the Supplemental Material were revised; the new Supplementary-Material.pdf includes the verification records. The release is v3.0.0 at https://github.com/Expwy9264/monitored-quantum-dynamics.

Version 3.0.1 (final mathematical repair): the proof of Lemma H.1 in Appendix H is repaired; the theorem statements are unchanged. The low-variance split is now \(V<M^{3/4}\) with a Hellinger-affinity argument; the high-variance case uses Berry--Esseen with error \(M^{-1/8}\). The scripts, CSV values, and figures are unchanged. The release is v3.0.1 at https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.1.

Version 3.0.2 (final submission): the explicit Eq. (12) derivation and Theorem 4.2 conditional-amplitude derivation are added; `instrument_rates.py` now checks the r=0, r=0.20, r=0.5 boundaries. The formulas and all numerical values are unchanged. The release is v3.0.2 at https://github.com/Expwy9264/monitored-quantum-dynamics/releases/tag/v3.0.2.
