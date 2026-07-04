"""ESPF QM/MM embedding and the general ``MMBackend`` interface.

Placeholder. ``oqp.library.qmmm_connectivity`` -> ``connectivity.py``,
``oqp.library.qmmm_driver`` -> ``driver.py`` + ``backends/openmm.py``
(``OpenMMBackend``, the reference implementation, behind the ``openmm`` extra),
and ``oqp.library.qmmm_md`` -> ``md.py`` will be moved here during extraction
step 4. All ESP / ESPF / coupling / frontier-charge math lives in this generic
layer; a backend supplies only positions, MM charges, MM energy, and MM forces.
"""
