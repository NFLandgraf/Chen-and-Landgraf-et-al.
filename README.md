Locus coeruleus α-synuclein pathology impairs spatial encoding via hippocampal catecholamine imbalance

Weilin Chen*, Nicolas F. Landgraf*, Felix L. Struebing, Giacomo Berg, Theresa Niedermeier, Yuxiao Zhang, Yingyang He, Stefan Lässer, Johannes Gnörich, Pan Gao, Brigitte Nuscher, Ilias Masouris, Rudolf A. Werner, Günter
Höglinger, Johanna Gentz, Gerda Mitteregger-Kretzschmar, Matthias Brendel, Thomas Koeglsperger, Paul L. C. Feyen, Jochen Herms and Lars Paeger


The scripts cover Y-maze behavior, two-photon axonal calcium imaging, fiber photometry, miniscope calcium imaging, and post-mortem axon tracing.

This README describes the eight supplied source files and their usage:
[Chen_Landgraf_Y-maze_Fig2.py]            Define maze regions, mask/crop videos, and calculate arm-entry sequences and spontaneous alternation from existing tracking data.
[Chen_Landgraf_AxonImage_Fig4__Prep.py]	  Prepare axonal imaging TIFFs, perform Suite2p motion correction, and provide Fiji macros for projection and manual ROI trace extraction.
[Chen_Landgraf_AxonImage_Fig4_Airpuff.py] Analyze axonal fluorescence responses aligned to airpuff events; calculate response peaks and area under the curve (AUC).
[Chen_Landgraf_AxonImage_FigS4_Spont.py]	Analyze spontaneous axonal fluorescence variability and power spectra, and deconvolved activity amplitude distributions.
[Chen_Landgraf_FiberPhotometry_Fig4.py]	  Process Doric photometry recordings, align fluorescence to stimulus events, and calculate event responses, peaks, and AUC.
[Chen_Landgraf_Miniscope_Fig6_Prep.py]	  Prepare Inscopix recordings, extract footprint-weighted fluorescence, evaluate cell quality, run CASCADE, and merge neural and tracking tables.
[Chen_Landgraf_Miniscope_Fig6_SI.py]      Analyze estimated spiking, activity–speed relationships, and spatial information; includes optional position decoding.
[Chen_Landgraf_PostMortem_Fig7.py]	      Summarize traced axon line lengths and counts from spatial annotations, calculate density measures, and generate a PDF report.

Inscopix processing, CaImAn quality control, CASCADE, and Suite2p may require separate environments.

Paper: [FULL PUBLICATION OR PREPRINT CITATION].
Code version: [RELEASE TAG].
Archived code DOI: [VERSION-SPECIFIC ZENODO DOI].

Original information required to reanalyze the data in this paper is available from Lars Paeger (Lars.Paeger@dzne.de) upon request.
For questions about these scripts or access to the required inputs, contact Lars Paeger (Lars.Paeger@dzne.de).
